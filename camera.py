import cv2
import numpy as np
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import dlib
import mediapipe as mp
import face_recognition
from scipy.spatial import distance as dist
import time
import json
from dataclasses import dataclass
from typing import List, Tuple, Optional
import math

@dataclass
class FaceData:
    """Data structure for face tracking"""
    id: int
    landmarks: np.ndarray
    bounding_box: Tuple[int, int, int, int]
    rotation: np.ndarray
    translation: np.ndarray
    emotion: str = "neutral"
    confidence: float = 0.0

class VirtualCamera:
    """Simulated virtual camera system"""
    
    def __init__(self, camera_id=0, width=1280, height=720):
        self.camera_id = camera_id
        self.width = width
        self.height = height
        self.cap = None
        self.calibration_matrix = None
        self.distortion_coeffs = None
        self.setup_calibration()
        
    def setup_calibration(self):
        """Setup camera calibration parameters"""
        # Simplified calibration matrix (would be calibrated from actual camera)
        fx, fy = 800, 800  # Focal length
        cx, cy = self.width // 2, self.height // 2
        
        self.calibration_matrix = np.array([
            [fx, 0, cx],
            [0, fy, cy],
            [0, 0, 1]
        ], dtype=np.float32)
        
        self.distortion_coeffs = np.zeros((4, 1), dtype=np.float32)
        
    def start(self):
        """Start camera capture"""
        self.cap = cv2.VideoCapture(self.camera_id)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        
        if not self.cap.isOpened():
            print(f"Error: Cannot open camera {self.camera_id}")
            return False
        return True
    
    def get_frame(self):
        """Get current frame from camera"""
        if self.cap is None:
            return None
            
        ret, frame = self.cap.read()
        if ret:
            return cv2.flip(frame, 1)  # Mirror effect
        return None
    
    def release(self):
        """Release camera resources"""
        if self.cap:
            self.cap.release()
    
    def get_projection_matrix(self, near=0.1, far=100.0):
        """Get OpenGL projection matrix from camera parameters"""
        fx = self.calibration_matrix[0, 0]
        fy = self.calibration_matrix[1, 1]
        cx = self.calibration_matrix[0, 2]
        cy = self.calibration_matrix[1, 2]
        
        # Convert to OpenGL projection matrix
        proj_matrix = np.zeros((4, 4), dtype=np.float32)
        proj_matrix[0, 0] = 2 * fx / self.width
        proj_matrix[1, 1] = 2 * fy / self.height
        proj_matrix[0, 2] = 1 - 2 * cx / self.width
        proj_matrix[1, 2] = 2 * cy / self.height - 1
        proj_matrix[2, 2] = -(far + near) / (far - near)
        proj_matrix[2, 3] = -2 * far * near / (far - near)
        proj_matrix[3, 2] = -1
        
        return proj_matrix

class Lamb3DModel:
    """3D Lamb model for OpenGL rendering"""
    
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.colors = []
        self.texture = None
        self.load_model()
        
    def load_model(self):
        """Create a 3D lamb model (simplified)"""
        # Create a cute lamb model using vertices and faces
        # Body - ellipsoid
        body_radius = 0.5
        body_height = 0.8
        
        # Head - sphere
        head_radius = 0.3
        head_offset = 0.6
        
        # Legs - cylinders
        leg_radius = 0.08
        leg_height = 0.4
        
        # Ears - cones
        ear_height = 0.2
        ear_radius = 0.1
        
        # Generate vertices
        self.vertices = []
        
        # Body (ellipsoid)
        num_segments = 16
        for i in range(num_segments):
            theta = 2 * np.pi * i / num_segments
            for j in range(num_segments // 2):
                phi = np.pi * j / (num_segments // 2) - np.pi / 2
                x = body_radius * np.cos(theta) * np.cos(phi)
                y = body_height * np.sin(phi) * 0.5
                z = body_radius * np.sin(theta) * np.cos(phi)
                self.vertices.append([x, y, z])
        
        # Head (sphere)
        head_vertices = 8
        for i in range(head_vertices):
            theta = 2 * np.pi * i / head_vertices
            for j in range(head_vertices // 2):
                phi = np.pi * j / (head_vertices // 2) - np.pi / 2
                x = head_radius * np.cos(theta) * np.cos(phi) + head_offset
                y = head_radius * np.sin(phi) + 0.2
                z = head_radius * np.sin(theta) * np.cos(phi)
                self.vertices.append([x, y, z])
        
        # Legs (4 cylinders)
        leg_positions = [(-0.3, -0.4, -0.3), (0.3, -0.4, -0.3),
                         (-0.3, -0.4, 0.3), (0.3, -0.4, 0.3)]
        
        for pos in leg_positions:
            for i in range(8):
                theta = 2 * np.pi * i / 8
                x = leg_radius * np.cos(theta) + pos[0]
                z = leg_radius * np.sin(theta) + pos[2]
                
                # Bottom of leg
                self.vertices.append([x, -body_height/2, z])
                # Top of leg
                self.vertices.append([x, -body_height/2 + leg_height, z])
        
        # Ears (2 cones)
        ear_positions = [(head_offset + 0.15, 0.3, 0.1),
                         (head_offset + 0.15, 0.3, -0.1)]
        
        for pos in ear_positions:
            # Base of ear
            for i in range(6):
                theta = 2 * np.pi * i / 6
                x = ear_radius * np.cos(theta) + pos[0]
                y = pos[1]
                z = ear_radius * np.sin(theta) + pos[2]
                self.vertices.append([x, y, z])
            
            # Tip of ear
            self.vertices.append([pos[0], pos[1] + ear_height, pos[2]])
        
        self.vertices = np.array(self.vertices, dtype=np.float32)
        
        # Generate colors (white wool with pink ears/nose)
        self.colors = []
        num_body_vertices = num_segments * (num_segments // 2)
        num_head_vertices = head_vertices * (head_vertices // 2)
        
        # Body - white
        for _ in range(num_body_vertices):
            self.colors.extend([1.0, 1.0, 1.0, 1.0])  # White
            
        # Head - light gray
        for _ in range(num_head_vertices):
            self.colors.extend([0.9, 0.9, 0.9, 1.0])  # Light gray
            
        # Legs - dark gray
        for _ in range(4 * 8 * 2):  # 4 legs * 8 segments * 2 vertices per segment
            self.colors.extend([0.4, 0.4, 0.4, 1.0])  # Dark gray
            
        # Ears - pink
        for _ in range(2 * 7):  # 2 ears * 7 vertices per ear
            self.colors.extend([1.0, 0.7, 0.7, 1.0])  # Pink
            
        self.colors = np.array(self.colors, dtype=np.float32)
        
    def draw(self):
        """Draw the 3D lamb model"""
        glEnableClientState(GL_VERTEX_ARRAY)
        glEnableClientState(GL_COLOR_ARRAY)
        
        glVertexPointer(3, GL_FLOAT, 0, self.vertices)
        glColorPointer(4, GL_FLOAT, 0, self.colors)
        
        # Draw as points for now (simplified)
        glDrawArrays(GL_POINTS, 0, len(self.vertices))
        
        glDisableClientState(GL_VERTEX_ARRAY)
        glDisableClientState(GL_COLOR_ARRAY)

class FaceTracker:
    """Face tracking using multiple methods"""
    
    def __init__(self, method='mediapipe'):
        self.method = method
        self.faces = []
        self.face_encodings = {}
        
        if method == 'dlib':
            self.detector = dlib.get_frontal_face_detector()
            self.predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
        elif method == 'mediapipe':
            self.mp_face_mesh = mp.solutions.face_mesh
            self.face_mesh = self.mp_face_mesh.FaceMesh(
                max_num_faces=5,
                refine_landmarks=True,
                min_detection_confidence=0.5,
                min_tracking_confidence=0.5
            )
        elif method == 'face_recognition':
            # For known face recognition
            pass
            
        # 3D model points for head pose estimation
        self.model_points = np.array([
            (0.0, 0.0, 0.0),             # Nose tip
            (0.0, -330.0, -65.0),        # Chin
            (-225.0, 170.0, -135.0),     # Left eye left corner
            (225.0, 170.0, -135.0),      # Right eye right corner
            (-150.0, -150.0, -125.0),    # Left mouth corner
            (150.0, -150.0, -125.0)      # Right mouth corner
        ], dtype=np.float32)
        
    def detect_faces(self, frame):
        """Detect faces in frame using selected method"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.faces = []
        
        if self.method == 'dlib':
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            rects = self.detector(gray, 0)
            
            for i, rect in enumerate(rects):
                shape = self.predictor(gray, rect)
                landmarks = np.array([[p.x, p.y] for p in shape.parts()])
                
                # Get bounding box
                x, y, w, h = rect.left(), rect.top(), rect.width(), rect.height()
                
                # Estimate head pose
                rotation, translation = self.estimate_head_pose(landmarks)
                
                face_data = FaceData(
                    id=i,
                    landmarks=landmarks,
                    bounding_box=(x, y, w, h),
                    rotation=rotation,
                    translation=translation
                )
                self.faces.append(face_data)
                
        elif self.method == 'mediapipe':
            results = self.face_mesh.process(rgb_frame)
            
            if results.multi_face_landmarks:
                for i, face_landmarks in enumerate(results.multi_face_landmarks):
                    h, w = frame.shape[:2]
                    landmarks = []
                    
                    for landmark in face_landmarks.landmark:
                        x = int(landmark.x * w)
                        y = int(landmark.y * h)
                        landmarks.append([x, y])
                    
                    landmarks = np.array(landmarks)
                    
                    # Get bounding box
                    x_min = int(np.min(landmarks[:, 0]))
                    y_min = int(np.min(landmarks[:, 1]))
                    x_max = int(np.max(landmarks[:, 0]))
                    y_max = int(np.max(landmarks[:, 1]))
                    
                    # Estimate head pose (simplified)
                    rotation = np.zeros((3, 1), dtype=np.float32)
                    translation = np.zeros((3, 1), dtype=np.float32)
                    
                    face_data = FaceData(
                        id=i,
                        landmarks=landmarks,
                        bounding_box=(x_min, y_min, x_max - x_min, y_max - y_min),
                        rotation=rotation,
                        translation=translation
                    )
                    self.faces.append(face_data)
        
        return self.faces
    
    def estimate_head_pose(self, landmarks):
        """Estimate head pose using solvePnP"""
        # 2D image points from landmarks (indices for 68-point model)
        image_points = np.array([
            landmarks[30],  # Nose tip
            landmarks[8],   # Chin
            landmarks[36],  # Left eye left corner
            landmarks[45],  # Right eye right corner
            landmarks[48],  # Left mouth corner
            landmarks[54]   # Right mouth corner
        ], dtype=np.float32)
        
        # Camera matrix (assume no distortion for simplicity)
        camera_matrix = np.array([
            [800, 0, 320],
            [0, 800, 240],
            [0, 0, 1]
        ], dtype=np.float32)
        
        # Assume no lens distortion
        dist_coeffs = np.zeros((4, 1))
        
        # Solve for pose
        success, rotation_vector, translation_vector = cv2.solvePnP(
            self.model_points,
            image_points,
            camera_matrix,
            dist_coeffs
        )
        
        if success:
            return rotation_vector, translation_vector
        else:
            return np.zeros((3, 1)), np.zeros((3, 1))
    
    def detect_emotion(self, face_region):
        """Simple emotion detection based on facial landmarks"""
        # This is a simplified version - in reality would use a trained model
        if len(face_region) == 0:
            return "neutral", 0.0
        
        # Convert to grayscale for processing
        gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY) if len(face_region.shape) == 3 else face_region
        
        # Simplified emotion detection logic
        # In practice, you'd use a proper emotion detection model
        return "happy", 0.7

class ARLambRenderer:
    """Augmented Reality renderer for lambs on faces"""
    
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        self.lamb_models = []
        self.lamb_textures = {}
        self.particles = []
        self.light_position = [2.0, 2.0, 2.0]
        self.init_opengl()
        
    def init_opengl(self):
        """Initialize OpenGL context"""
        pygame.init()
        pygame.display.set_mode((self.width, self.height), DOUBLEBUF | OPENGL)
        
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_LIGHTING)
        glEnable(GL_LIGHT0)
        glEnable(GL_COLOR_MATERIAL)
        
        # Set up lighting
        glLightfv(GL_LIGHT0, GL_POSITION, self.light_position)
        glLightfv(GL_LIGHT0, GL_AMBIENT, [0.2, 0.2, 0.2, 1.0])
        glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.8, 0.8, 0.8, 1.0])
        glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
        
        # Set material properties
        glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
        
        # Set background color
        glClearColor(0.0, 0.0, 0.0, 0.0)  # Transparent background
        
    def create_lamb_model(self, style="cute"):
        """Create a 3D lamb model with specified style"""
        lamb = Lamb3DModel()
        self.lamb_models.append(lamb)
        return lamb
    
    def render_lamb_on_face(self, face_data, projection_matrix):
        """Render a lamb on a detected face"""
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        
        # Load projection matrix
        glMultMatrixf(projection_matrix.T)
        
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        
        # Set up view based on face pose
        rotation = face_data.rotation
        translation = face_data.translation
        
        # Create model-view matrix from face pose
        rotation_matrix, _ = cv2.Rodrigues(rotation)
        
        # Convert to OpenGL coordinate system
        model_view = np.eye(4, dtype=np.float32)
        model_view[:3, :3] = rotation_matrix.T
        model_view[:3, 3] = -translation.flatten()
        
        # Apply transformations
        glMultMatrixf(model_view.T)
        
        # Scale and position lamb on head
        x, y, w, h = face_data.bounding_box
        scale = w / 200.0  # Scale based on face width
        
        glTranslatef(0, h * 0.3, 0)  # Position above head
        glScalef(scale, scale, scale)
        
        # Draw lamb
        if self.lamb_models:
            self.lamb_models[0].draw()
    
    def add_particles(self, position, count=10):
        """Add particle effects around lamb"""
        for _ in range(count):
            particle = {
                'position': np.array(position, dtype=np.float32),
                'velocity': np.random.uniform(-0.1, 0.1, 3),
                'color': np.random.uniform(0.5, 1.0, 4),
                'size': np.random.uniform(0.01, 0.05),
                'life': 1.0
            }
            self.particles.append(particle)
    
    def update_particles(self):
        """Update particle positions and lifetimes"""
        for particle in self.particles[:]:
            particle['position'] += particle['velocity']
            particle['life'] -= 0.01
            particle['velocity'] *= 0.95  # Damping
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def render_particles(self):
        """Render particle effects"""
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        
        for particle in self.particles:
            glPushMatrix()
            glTranslatef(*particle['position'])
            glColor4f(*particle['color'])
            
            # Draw particle as point
            glPointSize(particle['size'] * 100)
            glBegin(GL_POINTS)
            glVertex3f(0, 0, 0)
            glEnd()
            
            glPopMatrix()
        
        glEnable(GL_LIGHTING)
        glDisable(GL_BLEND)
    
    def get_opengl_frame(self):
        """Get rendered OpenGL frame as numpy array"""
        # Get pixel data from OpenGL buffer
        glPixelStorei(GL_PACK_ALIGNMENT, 1)
        data = glReadPixels(0, 0, self.width, self.height, GL_RGBA, GL_UNSIGNED_BYTE)
        
        # Convert to numpy array and flip vertically
        image = np.frombuffer(data, dtype=np.uint8).reshape(self.height, self.width, 4)
        image = np.flipud(image)
        
        return cv2.cvtColor(image, cv2.COLOR_RGBA2BGRA)

class fcrownariskARSystem:
    """Main AR system for fcrownarisk's face and lambs"""
    
    def __init__(self):
        self.camera = VirtualCamera()
        self.face_tracker = FaceTracker(method='mediapipe')
        self.ar_renderer = ARLambRenderer()
        self.running = False
        self.effects_enabled = True
        self.lamb_count = 0
        self.face_history = []
        
    def initialize(self):
        """Initialize all components"""
        print("Initializing fcrownarisk AR System...")
        
        # Start camera
        if not self.camera.start():
            return False
        
        # Create lamb models
        for i in range(3):  # Create 3 different lamb styles
            self.ar_renderer.create_lamb_model()
        
        print(f"System initialized with {len(self.ar_renderer.lamb_models)} lamb models")
        return True
    
    def process_frame(self):
        """Process a single frame"""
        # Get camera frame
        frame = self.camera.get_frame()
        if frame is None:
            return None
        
        # Detect faces
        faces = self.face_tracker.detect_faces(frame)
        
        # Clear OpenGL buffer
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # Get projection matrix
        projection_matrix = self.camera.get_projection_matrix()
        
        # Render lamb for each face
        for i, face in enumerate(faces):
            # Assign emotion
            x, y, w, h = face.bounding_box
            face_region = frame[y:y+h, x:x+w]
            emotion, confidence = self.face_tracker.detect_emotion(face_region)
            face.emotion = emotion
            face.confidence = confidence
            
            # Render lamb on face
            self.ar_renderer.render_lamb_on_face(face, projection_matrix)
            
            # Add effects based on emotion
            if emotion == "happy" and self.effects_enabled:
                center = (x + w // 2, y + h // 2)
                self.ar_renderer.add_particles([center[0]/self.camera.width, 
                                              center[1]/self.camera.height, 0])
        
        # Update and render particles
        self.ar_renderer.update_particles()
        self.ar_renderer.render_particles()
        
        # Get OpenGL rendered frame
        ar_frame = self.ar_renderer.get_opengl_frame()
        
        # Blend AR frame with camera frame
        result = self.blend_frames(frame, ar_frame)
        
        # Add UI overlay
        result = self.add_ui_overlay(result, faces)
        
        # Update face history
        self.face_history.append({
            'timestamp': time.time(),
            'face_count': len(faces),
            'emotions': [face.emotion for face in faces]
        })
        
        # Keep only recent history
        if len(self.face_history) > 100:
            self.face_history = self.face_history[-100:]
        
        return result
    
    def blend_frames(self, camera_frame, ar_frame):
        """Blend camera frame with AR overlay"""
        # Convert camera frame to BGRA
        camera_bgra = cv2.cvtColor(camera_frame, cv2.COLOR_BGR2BGRA)
        
        # Create alpha mask from AR frame
        alpha_mask = ar_frame[:, :, 3] / 255.0
        
        # Blend frames
        result = np.zeros_like(camera_bgra, dtype=np.float32)
        
        for c in range(3):  # RGB channels
            result[:, :, c] = (1 - alpha_mask) * camera_bgra[:, :, c] + \
                              alpha_mask * ar_frame[:, :, c]
        
        # Keep alpha channel from AR frame
        result[:, :, 3] = 255
        
        return result.astype(np.uint8)
    
    def add_ui_overlay(self, frame, faces):
        """Add UI information overlay"""
        h, w = frame.shape[:2]
        
        # Add header
        cv2.putText(frame, f"fcrownarisk AR System - Lambs: {len(self.ar_renderer.lamb_models)}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # Add face information
        for i, face in enumerate(faces):
            x, y, w_face, h_face = face.bounding_box
            
            # Draw face bounding box
            color = (0, 255, 0) if face.emotion == "happy" else (255, 0, 0)
            cv2.rectangle(frame, (x, y), (x + w_face, y + h_face), color, 2)
            
            # Draw face ID and emotion
            cv2.putText(frame, f"Face {i}: {face.emotion} ({face.confidence:.2f})", 
                       (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            # Draw landmarks (simplified)
            for point in face.landmarks[::10]:  # Every 10th point
                cv2.circle(frame, tuple(point.astype(int)), 2, (255, 255, 0), -1)
        
        # Add FPS counter
        if hasattr(self, 'last_time'):
            current_time = time.time()
            fps = 1.0 / (current_time - self.last_time)
            cv2.putText(frame, f"FPS: {fps:.1f}", (w - 150, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            self.last_time = current_time
        else:
            self.last_time = time.time()
        
        # Add instructions
        instructions = [
            "Controls:",
            "SPACE - Toggle effects",
            "L - Add lamb",
            "R - Remove lamb",
            "ESC - Exit"
        ]
        
        for i, text in enumerate(instructions):
            cv2.putText(frame, text, (10, h - 30 - i*25), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        return frame
    
    def run(self):
        """Main run loop"""
        if not self.initialize():
            print("Failed to initialize system")
            return
        
        self.running = True
        print("Starting AR system. Press ESC to exit.")
        
        while self.running:
            # Process events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                    elif event.key == pygame.K_SPACE:
                        self.effects_enabled = not self.effects_enabled
                    elif event.key == pygame.K_l:
                        self.ar_renderer.create_lamb_model()
                    elif event.key == pygame.K_r:
                        if self.ar_renderer.lamb_models:
                            self.ar_renderer.lamb_models.pop()
            
            # Process frame
            result = self.process_frame()
            
            if result is not None:
                # Display result
                cv2.imshow('fcrownarisk AR - Face & Lambs', result)
            
            # Check for exit key
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC
                break
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("Cleaning up...")
        self.camera.release()
        cv2.destroyAllWindows()
        pygame.quit()
    
    def save_session_data(self, filename="fcrownarisk_ar_session.json"):
        """Save session data to JSON file"""
        data = {
            'timestamp': time.time(),
            'face_detections': len(self.face_history),
            'average_faces': np.mean([h['face_count'] for h in self.face_history]) if self.face_history else 0,
            'emotion_distribution': {},
            'lamb_models_count': len(self.ar_renderer.lamb_models),
            'effects_enabled': self.effects_enabled
        }
        
        # Count emotions
        all_emotions = []
        for h in self.face_history:
            all_emotions.extend(h['emotions'])
        
        for emotion in set(all_emotions):
            data['emotion_distribution'][emotion] = all_emotions.count(emotion) / len(all_emotions) if all_emotions else 0
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Session data saved to {filename}")

# Additional specialized classes for enhanced features

class EmotionalLambController:
    """Control lamb behavior based on emotions"""
    
    def __init__(self):
        self.emotion_to_animation = {
            'happy': self.happy_animation,
            'neutral': self.neutral_animation,
            'sad': self.sad_animation,
            'surprised': self.surprised_animation,
            'angry': self.angry_animation
        }
        self.current_animation = None
        self.animation_time = 0
        
    def update_lamb_behavior(self, lamb_model, emotion, delta_time):
        """Update lamb behavior based on emotion"""
        if emotion in self.emotion_to_animation:
            self.current_animation = self.emotion_to_animation[emotion]
            self.animation_time += delta_time
            self.current_animation(lamb_model, self.animation_time)
    
    def happy_animation(self, lamb, time):
        """Happy animation - bouncing and spinning"""
        bounce_height = 0.1 * abs(np.sin(time * 2))
        spin_angle = time * 2
        
        glTranslatef(0, bounce_height, 0)
        glRotatef(spin_angle * 180 / np.pi, 0, 1, 0)
    
    def sad_animation(self, lamb, time):
        """Sad animation - drooping"""
        droop_angle = 15 * abs(np.sin(time * 0.5))
        glRotatef(droop_angle, 0, 0, 1)
    
    def surprised_animation(self, lamb, time):
        """Surprised animation - jumping"""
        jump_height = 0.2 * abs(np.sin(time * 3))
        scale_factor = 1.0 + 0.1 * abs(np.sin(time * 5))
        
        glTranslatef(0, jump_height, 0)
        glScalef(scale_factor, scale_factor, scale_factor)
    
    def angry_animation(self, lamb, time):
        """Angry animation - shaking"""
        shake_x = 0.05 * np.sin(time * 10)
        shake_y = 0.05 * np.sin(time * 12)
        
        glTranslatef(shake_x, shake_y, 0)
        # Change color to reddish
        glColor3f(1.0, 0.7, 0.7)

class GestureController:
    """Recognize gestures for interaction"""
    
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.gesture_history = []
        
    def detect_gestures(self, frame):
        """Detect hand gestures"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        gestures = []
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                gesture = self.classify_gesture(hand_landmarks)
                gestures.append(gesture)
        
        return gestures
    
    def classify_gesture(self, landmarks):
        """Classify hand gesture"""
        # Simplified gesture classification
        # Get key points
        thumb_tip = landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP]
        index_tip = landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
        middle_tip = landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
        
        # Calculate distances
        thumb_index_dist = dist.euclidean(
            [thumb_tip.x, thumb_tip.y],
            [index_tip.x, index_tip.y]
        )
        
        # Basic gesture recognition
        if thumb_index_dist < 0.05:
            return "pinch"
        elif index_tip.y < landmarks.landmark[self.mp_hands.HandLandmark.WRIST].y:
            return "point_up"
        else:
            return "open_hand"

class MultiLambSwarm:
    """Manage multiple lambs as a swarm"""
    
    def __init__(self, max_lambs=20):
        self.max_lambs = max_lambs
        self.lambs = []
        self.swarm_center = np.zeros(3)
        self.cohesion_weight = 0.5
        self.separation_weight = 0.7
        self.alignment_weight = 0.3
        
    def update_swarm(self, faces):
        """Update lamb swarm behavior"""
        if not self.lambs:
            return
        
        # Update swarm center based on faces
        if faces:
            face_positions = []
            for face in faces:
                x, y, w, h = face.bounding_box
                face_pos = np.array([x + w/2, y + h/2, 0])
                face_positions.append(face_pos)
            
            self.swarm_center = np.mean(face_positions, axis=0) if face_positions else np.zeros(3)
        
        # Update each lamb
        for lamb in self.lambs:
            # Cohesion: move toward swarm center
            cohesion = (self.swarm_center - lamb.position) * self.cohesion_weight
            
            # Separation: avoid other lambs
            separation = np.zeros(3)
            for other in self.lambs:
                if other is not lamb:
                    distance = np.linalg.norm(lamb.position - other.position)
                    if distance < 50:  # Separation distance
                        separation -= (other.position - lamb.position) / distance
            
            separation *= self.separation_weight
            
            # Alignment: match velocity with neighbors
            alignment = np.zeros(3)
            neighbor_count = 0
            for other in self.lambs:
                if other is not lamb and np.linalg.norm(lamb.position - other.position) < 100:
                    alignment += other.velocity
                    neighbor_count += 1
            
            if neighbor_count > 0:
                alignment = (alignment / neighbor_count - lamb.velocity) * self.alignment_weight
            
            # Update velocity and position
            lamb.velocity += cohesion + separation + alignment
            lamb.velocity *= 0.95  # Damping
            lamb.position += lamb.velocity

# Main execution with enhanced features
def main():
    """Main function with enhanced AR system"""
    print("=" * 60)
    print("fcrownarisk AR Face & Lamb System")
    print("=" * 60)
    
    # Create enhanced system
    ar_system = fcrownariskARSystem()
    
    # Add additional controllers
    emotion_controller = EmotionalLambController()
    gesture_controller = GestureController()
    lamb_swarm = MultiLambSwarm()
    
    # Run the system
    try:
        ar_system.run()
        
        # Save session data
        ar_system.save_session_data()
        
        print("\nSession Summary:")
        print(f"Total face detections: {len(ar_system.face_history)}")
        print(f"Max faces detected: {max([h['face_count'] for h in ar_system.face_history]) if ar_system.face_history else 0}")
        print(f"Lamb models created: {len(ar_system.ar_renderer.lamb_models)}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("AR System terminated")
    print("=" * 60)

# Alternative: Simplified version for testing
def simplified_test():
    """Simplified test version without OpenGL"""
    camera = VirtualCamera()
    face_tracker = FaceTracker(method='mediapipe')
    
    if not camera.start():
        return
    
    print("Running simplified face detection test...")
    print("Press 'q' to quit")
    
    while True:
        frame = camera.get_frame()
        if frame is None:
            break
        
        # Detect faces
        faces = face_tracker.detect_faces(frame)
        
        # Draw faces and lambs (2D for simplicity)
        for face in faces:
            x, y, w, h = face.bounding_box
            
            # Draw face bounding box
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Draw simple lamb icon on forehead
            lamb_x = x + w // 2
            lamb_y = y - 30
            
            # Draw lamb body (circle)
            cv2.circle(frame, (lamb_x, lamb_y), 20, (255, 255, 255), -1)
            
            # Draw lamb head (smaller circle)
            cv2.circle(frame, (lamb_x, lamb_y - 15), 10, (255, 255, 255), -1)
            
            # Draw ears
            cv2.circle(frame, (lamb_x - 8, lamb_y - 20), 5, (255, 200, 200), -1)
            cv2.circle(frame, (lamb_x + 8, lamb_y - 20), 5, (255, 200, 200), -1)
            
            # Add label
            cv2.putText(frame, f"Lamb", (lamb_x - 15, lamb_y + 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Add info text
        cv2.putText(frame, f"Faces: {len(faces)}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        
        # Show frame
        cv2.imshow('fcrownarisk Face & Lambs (Test)', frame)
        
        # Check for quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Check for required packages
    try:
        import pygame
        import dlib
        import mediapipe
        import face_recognition
        
        # Run full AR system
        main()
        
    except ImportError as e:
        print(f"Missing package: {e}")
        print("Running simplified test instead...")
        simplified_test()