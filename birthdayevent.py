import datetime
import json
from dataclasses import dataclass
from typing import List, Dict, Optional
import random

@dataclass
class BirthdayInfo:
    """Represents birthday information"""
    year: int
    month: int
    day: int
    name: str = "User"
    
    def get_age(self) -> int:
        """Calculate current age"""
        today = datetime.date.today()
        birth_date = datetime.date(self.year, self.month, self.day)
        age = today.year - birth_date.year
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1
        return age
    
    def get_zodiac_sign(self) -> str:
        """Determine zodiac sign based on birthday"""
        day = self.day
        month = self.month
        
        zodiac_dates = [
            (1, 20, "Capricorn", "Aquarius"),
            (2, 19, "Aquarius", "Pisces"),
            (3, 20, "Pisces", "Aries"),
            (4, 20, "Aries", "Taurus"),
            (5, 21, "Taurus", "Gemini"),
            (6, 21, "Gemini", "Cancer"),
            (7, 22, "Cancer", "Leo"),
            (8, 23, "Leo", "Virgo"),
            (9, 23, "Virgo", "Libra"),
            (10, 23, "Libra", "Scorpio"),
            (11, 22, "Scorpio", "Sagittarius"),
            (12, 21, "Sagittarius", "Capricorn")
        ]
        
        for i, (start_month, start_day, sign_before, sign_after) in enumerate(zodiac_dates):
            if (month == start_month and day >= start_day) or \
               (month == (start_month % 12) + 1 and day < start_day):
                return sign_after if day >= start_day else sign_before
        return "Unknown"

class VideoSegment:
    """Represents a video segment with content"""
    def __init__(self, duration: float, content_type: str, content: str, 
                 metadata: Optional[Dict] = None):
        self.duration = duration
        self.content_type = content_type
        self.content = content
        self.metadata = metadata or {}
        
    def to_dict(self) -> Dict:
        """Convert segment to dictionary"""
        return {
            "duration": self.duration,
            "type": self.content_type,
            "content": self.content,
            "metadata": self.metadata
        }

class BirthdayVideoGenerator:
    """Generates personalized birthday video content"""
    
    def __init__(self, birthday: BirthdayInfo):
        self.birthday = birthday
        self.age = birthday.get_age()
        self.zodiac = birthday.get_zodiac_sign()
        self.segments = []
        
    def _get_birthday_messages(self) -> List[str]:
        """Generate personalized birthday messages"""
        messages = [
            f"Happy {self.age}th Birthday, {self.birthday.name}! 🎉",
            f"Born on {self.birthday.month}/{self.birthday.day}/{self.birthday.year}",
            f"Your zodiac sign is {self.zodiac}",
            f"Turning {self.age} looks amazing on you!",
            f"Celebrating {self.age} wonderful years!",
            f"Wishing you a fantastic birthday filled with joy!"
        ]
        
        # Add age-specific messages
        if self.age == 18:
            messages.append("Welcome to adulthood! 🎊")
        elif self.age == 21:
            messages.append("Cheers to 21! 🥂")
        elif self.age == 30:
            messages.append("Welcome to your fabulous 30s!")
        elif self.age == 40:
            messages.append("40 and fabulous! ✨")
        elif self.age == 50:
            messages.append("Half a century of awesome! 🎂")
      
        return messages
    
    def _get_milestone_facts(self) -> Dict:
        """Get historical facts from birth year"""
        facts_2001 = {
            "events": [
                "9/11 terrorist attacks occurred",
                "Wikipedia was launched",
                "First iPod was released by Apple",
                "Harry Potter and the Sorcerer's Stone movie released",
                "First self-contained artificial heart implanted"
            ],
            "movies": [
                "Lord of the Rings: The Fellowship of the Ring",
                "Harry Potter and the Sorcerer's Stone",
                "Shrek",
                "Monsters, Inc.",
                "Ocean's Eleven"
            ],
            "songs": [
                "Hips Don't Lie - Shakira",
                "Complicated - Avril Lavigne",
                "Family Affair - Mary J. Blige",
                "Whenever, Wherever - Shakira"
            ],
            "technology": [
                "Windows XP was released",
                "First Wikipedia edit",
                "Apple opened first retail stores"
            ]
        }
        return facts_2001
    
    def generate_content_segments(self) -> List[VideoSegment]:
        """Generate video segments based on birthday"""
        
        # 1. Introduction segment
        intro = VideoSegment(
            duration=5.0,
            content_type="text",
            content=f"🎂 Birthday Celebration for {self.birthday.name} 🎂",
            metadata={"font_size": 48, "color": "#FF6B6B"}
        )
        self.segments.append(intro)
        
        # 2. Age reveal segment
        age_segment = VideoSegment(
            duration=4.0,
            content_type="text",
            content=f"Turning {self.age} today!",
            metadata={"font_size": 36, "color": "#4ECDC4"}
        )
        self.segments.append(age_segment)
        
        # 3. Zodiac segment
        zodiac_segment = VideoSegment(
            duration=4.0,
            content_type="text",
            content=f"✨ {self.zodiac} ✨\nYour zodiac sign",
            metadata={"font_size": 32, "color": "#FFD166"}
        )
        self.segments.append(zodiac_segment)
        
        # 4. Historical facts from birth year
        if self.birthday.year == 2001:
            facts = self._get_milestone_facts()
            fact = random.choice(facts["events"])
            fact_segment = VideoSegment(
                duration=6.0,
                content_type="text",
                content=f"📅 2001 Fact:\n{fact}",
                metadata={"font_size": 28, "color": "#06D6A0"}
            )
            self.segments.append(fact_segment)
            
        # 5. Birthday messages
        messages = self._get_birthday_messages()
        for i, message in enumerate(messages[3:6]):  # Show 3 random messages
            msg_segment = VideoSegment(
                duration=3.5,
                content_type="text",
                content=message,
                metadata={"font_size": 30, "color": "#118AB2"}
            )
            self.segments.append(msg_segment)
            
        # 6. Countdown segment
        countdown = VideoSegment(
            duration=3.0,
            content_type="animation",
            content="3... 2... 1... Happy Birthday! 🎊",
            metadata={"animation": "countdown", "duration": 3}
        )
        self.segments.append(countdown)
        
        return self.segments
    
    def generate_video_script(self) -> str:
        """Generate a video script with timings"""
        script = f"""# Birthday Video Script for {self.birthday.name}
# Generated: {datetime.datetime.now()}
# Age: {self.age}
# Zodiac: {self.zodiac}

[00:00 - 00:05] Opening: Birthday celebration title
[00:05 - 00:09] Age reveal: Turning {self.age}
[00:09 - 00:13] Zodiac: {self.zodiac} sign information
"""
        
        current_time = 13
        for segment in self.segments[3:]:
            start = current_time
            end = current_time + int(segment.duration)
            script += f"[{start:02d} - {end:02d}] {segment.content_type.upper()}: {segment.content}\n"
            current_time = end
            
        script += f"\nTotal Duration: {current_time} seconds"
        return script
    
    def export_to_json(self, filename: str = "birthday_video.json"):
        """Export video configuration to JSON"""
        data = {
            "birthday_info": {
                "name": self.birthday.name,
                "birth_date": f"{self.birthday.year}-{self.birthday.month:02d}-{self.birthday.day:02d}",
                "age": self.age,
                "zodiac": self.zodiac
            },
            "video_segments": [segment.to_dict() for segment in self.segments],
            "total_duration": sum(segment.duration for segment in self.segments),
            "generated_at": datetime.datetime.now().isoformat()
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"Video configuration exported to {filename}")

class InteractiveVideoPlayer:
    """Simulates an interactive video player"""
    
    def __init__(self, video_generator: BirthdayVideoGenerator):
        self.generator = video_generator
        self.segments = video_generator.generate_content_segments()
        
    def play(self):
        """Simulate playing the video"""
        print(f"\n{'='*60}")
        print(f"🎬 PLAYING BIRTHDAY VIDEO FOR {self.generator.birthday.name}")
        print(f"{'='*60}\n")
        
        for i, segment in enumerate(self.segments):
            print(f"[Segment {i+1}/{len(self.segments)}] {segment.duration}s")
            print(f"Type: {segment.content_type}")
            print(f"Content: {segment.content}")
            if segment.metadata:
                print(f"Metadata: {segment.metadata}")
            print("-" * 40)
            
    def interactive_quiz(self):
        """Interactive birthday quiz"""
        print(f"\n🎮 BIRTHDAY TRIVIA QUIZ")
        print(f"{'='*40}")
        
        questions = [
            {
                "question": f"How old is {self.generator.birthday.name}?",
                "answer": str(self.generator.age),
                "options": [str(self.generator.age - 1), str(self.generator.age), str(self.generator.age + 1)]
            },
            {
                "question": f"What is {self.generator.birthday.name}'s zodiac sign?",
                "answer": self.generator.zodiac,
                "options": [self.generator.zodiac, "Aries", "Leo", "Sagittarius"]
            }
        ]
        
        score = 0
        for i, q in enumerate(questions):
            print(f"\nQ{i+1}: {q['question']}")
            for j, option in enumerate(q['options']):
                print(f"  {j+1}. {option}")
            
            try:
                answer = int(input("Your answer (number): "))
                if q['options'][answer-1] == q['answer']:
                    print("✅ Correct!")
                    score += 1
                else:
                    print(f"❌ Wrong! The answer was: {q['answer']}")
            except:
                print(f"❌ Invalid input! The answer was: {q['answer']}")
                
        print(f"\n🎯 Quiz Score: {score}/{len(questions)}")

# Main execution
def main():
    # Create birthday instance
    birthday = BirthdayInfo(year=2001, month=6, day=17, name="Alex")
    
    # Generate video content
    print("🎥 Generating Birthday Video Framework...")
    generator = BirthdayVideoGenerator(birthday)
    
    # Generate and display script
    print("\n📜 VIDEO SCRIPT:")
    print(generator.generate_video_script())
    
    # Export to JSON
    generator.export_to_json()
    
    # Interactive player
    player = InteractiveVideoPlayer(generator)
    
    # Play video simulation
    player.play()
    
    # Interactive quiz
    player.interactive_quiz()
    
    # Additional features
    print(f"\n✨ FUN FACTS ABOUT {birthday.year}:")
    facts = generator._get_milestone_facts()
    for category, items in facts.items():
        print(f"\n{category.upper()}:")
        for item in items[:2]:  # Show first 2 items from each category
            print(f"  • {item}")

if __name__ == "__main__":
    main()