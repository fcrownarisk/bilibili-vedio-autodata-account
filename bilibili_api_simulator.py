# bilibili_api_simulator.py
import asyncio
import aiohttp
from typing import Optional
import hashlib
import time

class BilibiliAPISimulator:
    """Simulate Bilibili API calls for account operations"""
    
    BASE_URL = "https://api.bilibili.com/simulated"
    
    def __init__(self):
        self.session = None
        
    async def create_session(self):
        """Create aiohttp session"""
        self.session = aiohttp.ClientSession()
        
    async def close_session(self):
        """Close session"""
        if self.session:
            await self.session.close()
            
    async def check_username_availability(self, username: str) -> Dict:
        """Check if username is available"""
        await asyncio.sleep(0.1)  # Simulate network delay
        # Simulate 70% availability
        available = random.random() > 0.3
        return {
            "username": username,
            "available": available,
            "suggestions": self._generate_suggestions(username) if not available else []
        }
    
    async def register_account(self, account_data: Dict) -> Dict:
        """Simulate account registration"""
        await asyncio.sleep(0.5)
        
        # Generate verification data
        verification_token = hashlib.md5(
            f"{account_data['username']}{int(time.time())}".encode()
        ).hexdigest()[:8]
        
        return {
            "success": True,
            "message": "账号注册成功",
            "data": {
                "uid": str(10000000 + random.randint(1000, 9999)),
                "username": account_data["username"],
                "email_verification_required": True,
                "phone_verification_required": True,
                "verification_token": verification_token,
                "next_steps": [
                    "验证邮箱",
                    "绑定手机",
                    "完善个人资料",
                    "进行实名认证"
                ]
            }
        }
    
    async def upload_avatar(self, image_path: str) -> Dict:
        """Simulate avatar upload"""
        await asyncio.sleep(1.0)
        return {
            "success": True,
            "url": f"https://i0.hdslb.com/bfs/face/{hashlib.md5(image_path.encode()).hexdigest()}.jpg",
            "size": random.choice(["small", "medium", "large"]),
            "dimensions": "256x256"
        }
    
    async def get_recommended_tags(self, interests: List[str]) -> List[Dict]:
        """Get recommended tags based on interests"""
        await asyncio.sleep(0.2)
        
        tag_categories = {
            "technology": ["编程", "软件开发", "人工智能", "硬件", "网络安全"],
            "gaming": ["主机游戏", "PC游戏", "独立游戏", "游戏开发", "电子竞技"],
            "art": ["数字艺术", "概念设计", "3D建模", "动画", "插画"],
            "education": ["教程", "知识分享", "技能学习", "深度分析", "经验分享"]
        }
        
        recommended = []
        for interest in interests[:3]:  # Top 3 interests
            category = self._map_interest_to_category(interest)
            if category in tag_categories:
                recommended.extend(tag_categories[category])
        
        return list(set(recommended))[:10]  # Remove duplicates, max 10
    
    def _generate_suggestions(self, username: str) -> List[str]:
        """Generate alternative username suggestions"""
        suffixes = ["_official", "_channel", "_tv", "_bilibili", "_cn"]
        numbers = ["", str(random.randint(1, 999))]
        suggestions = []
        
        for suffix in suffixes[:2]:
            for num in numbers:
                suggestions.append(f"{username}{suffix}{num}")
        
        return suggestions
    
    def _map_interest_to_category(self, interest: str) -> str:
        """Map interest to tag category"""
        mapping = {
            "编程": "technology",
            "游戏": "gaming",
            "艺术": "art",
            "学习": "education",
            "技术": "technology",
            "设计": "art",
            "开发": "technology"
        }
        
        for key, value in mapping.items():
            if key in interest:
                return value
        
        return "technology"  # Default

class AccountManager:
    """Manage multiple generated accounts"""
    
    def __init__(self):
        self.accounts = []
        self.api = BilibiliAPISimulator()
        
    def generate_account_batch(self, count: int = 5) -> List[BilibiliAccount]:
        """Generate multiple accounts"""
        accounts = []
        generator = BilibiliAccountGenerator()
        
        for _ in range(count):
            account = generator.generate_account()
            accounts.append(account)
            
            # Add some variation
            time.sleep(0.01)
        
        self.accounts.extend(accounts)
        return accounts
    
    def analyze_accounts(self) -> Dict:
        """Analyze generated accounts for patterns"""
        if not self.accounts:
            return {}
        
        analysis = {
            "total_accounts": len(self.accounts),
            "username_patterns": self._analyze_username_patterns(),
            "common_tags": self._find_common_tags(),
            "level_distribution": self._analyze_levels(),
            "theme_distribution": self._analyze_themes(),
            "recommended_improvements": self._generate_recommendations()
        }
        
        return analysis
    
    def _analyze_username_patterns(self) -> Dict:
        """Analyze username patterns"""
        patterns = {
            "contains_underscore": 0,
            "contains_numbers": 0,
            "length_distribution": {},
            "word_combinations": 0
        }
        
        for account in self.accounts:
            username = account.username
            
            if "_" in username:
                patterns["contains_underscore"] += 1
            if any(char.isdigit() for char in username):
                patterns["contains_numbers"] += 1
            
            length = len(username)
            if length not in patterns["length_distribution"]:
                patterns["length_distribution"][length] = 0
            patterns["length_distribution"][length] += 1
            
            # Check for word combinations (simplified)
            if any(word in username.lower() for word in ["crown", "risk", "void", "edge"]):
                patterns["word_combinations"] += 1
        
        return patterns
    
    def _find_common_tags(self) -> List[str]:
        """Find most common tags across accounts"""
        tag_counts = {}
        
        for account in self.accounts:
            for tag in account.tags:
                if tag not in tag_counts:
                    tag_counts[tag] = 0
                tag_counts[tag] += 1
        
        # Sort by frequency
        sorted_tags = sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)
        return [tag for tag, count in sorted_tags[:10]]  # Top 10
    
    def _analyze_levels(self) -> Dict:
        """Analyze account level distribution"""
        level_counts = {}
        
        for account in self.accounts:
            level = account.level
            if level not in level_counts:
                level_counts[level] = 0
            level_counts[level] += 1
        
        return level_counts
    
    def _analyze_themes(self) -> Dict:
        """Analyze content theme distribution"""
        theme_counts = {}
        
        for account in self.accounts:
            for theme in account.content_themes:
                if theme not in theme_counts:
                    theme_counts[theme] = 0
                theme_counts[theme] += 1
        
        return theme_counts
    
    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []
        
        if len(self.accounts) < 3:
            recommendations.append("生成更多账号以获取更好的分析数据")
        
        # Check username patterns
        if any(account.username.islower() for account in self.accounts[:3]):
            recommendations.append("考虑使用大小写混合的用户名增加辨识度")
        
        # Check tag diversity
        common_tags = self._find_common_tags()
        if len(common_tags) < 5:
            recommendations.append("尝试使用更多样化的标签吸引不同观众群体")
        
        return recommendations

# FastAPI Web Interface
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="fcrownarisk风格B站账号生成器API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AccountRequest(BaseModel):
    """Request model for account generation"""
    count: int = 1
    include_video_ideas: bool = True
    include_schedule: bool = False
    style_preferences: Optional[Dict] = None

class StyleAnalysisRequest(BaseModel):
    """Request model for style analysis"""
    username: str
    interests: List[str]
    content_preferences: Optional[Dict] = None

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "Bilibili Account Generator",
        "version": "1.0.0",
        "style": "fcrownarisk-inspired",
        "endpoints": [
            "/generate-accounts",
            "/analyze-style",
            "/video-ideas",
            "/content-schedule"
        ]
    }

@app.post("/generate-accounts")
async def generate_accounts(request: AccountRequest):
    """Generate Bilibili accounts"""
    try:
        generator = BilibiliAccountGenerator()
        manager = AccountManager()
        
        accounts = manager.generate_account_batch(request.count)
        
        response = {
            "count": len(accounts),
            "accounts": []
        }
        
        for account in accounts:
            account_data = {
                "uid": account.uid,
                "username": account.username,
                "display_name": account.display_name,
                "signature": account.signature,
                "level": account.level,
                "followers": account.followers,
                "tags": account.tags,
                "content_themes": account.content_themes
            }
            
            if request.include_video_ideas:
                video_ideas = generator.content_gen.generate_video_ideas(3)
                account_data["video_ideas"] = video_ideas
            
            if request.include_schedule:
                schedule = generator.generate_content_schedule(1)
                account_data["content_schedule"] = schedule
            
            response["accounts"].append(account_data)
        
        # Add analysis if multiple accounts
        if request.count > 1:
            response["analysis"] = manager.analyze_accounts()
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-style")
async def analyze_style(request: StyleAnalysisRequest):
    """Analyze personal style based on inputs"""
    try:
        analyzer = fcrownariskStyleAnalyzer()
        base_style = analyzer.analyze_style()
        
        # Customize based on inputs
        customized_style = {
            **base_style,
            "user_interests": request.interests,
            "username_analysis": analyze_username_pattern(request.username),
            "recommended_content_themes": recommend_themes(request.interests),
            "color_palette_suggestions": generate_color_palette(request.username)
        }
        
        return {
            "analysis": customized_style,
            "recommendations": generate_recommendations(customized_style)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/video-ideas/{theme}")
async def get_video_ideas(theme: str, count: int = 5):
    """Get video ideas for specific theme"""
    try:
        generator = VideoContentGenerator()
        
        # Map theme to ContentTheme
        theme_map = {
            "tech": ContentTheme.TECH_REVIEW,
            "gaming": ContentTheme.GAMING,
            "programming": ContentTheme.PROGRAMMING,
            "art": ContentTheme.DIGITAL_ART,
            "ai": ContentTheme.AI_ART
        }
        
        # Generate ideas (filtering by theme in a real implementation)
        ideas = generator.generate_video_ideas(count)
        
        return {
            "theme": theme,
            "count": len(ideas),
            "ideas": ideas
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def analyze_username_pattern(username: str) -> Dict:
    """Analyze username pattern"""
    return {
        "length": len(username),
        "has_underscore": "_" in username,
        "has_numbers": any(char.isdigit() for char in username),
        "has_capital_letters": any(char.isupper() for char in username),
        "word_count": len(username.split("_")),
        "style_category": categorize_username_style(username)
    }

def categorize_username_style(username: str) -> str:
    """Categorize username style"""
    username_lower = username.lower()
    
    if any(word in username_lower for word in ["crown", "king", "royal"]):
        return "regal_fantasy"
    elif any(word in username_lower for word in ["risk", "danger", "edge"]):
        return "edgy_adventurous"
    elif any(word in username_lower for word in ["void", "dark", "shadow"]):
        return "dark_mysterious"
    elif any(word in username_lower for word in ["cyber", "tech", "digital"]):
        return "tech_futuristic"
    elif any(word in username_lower for word in ["neo", "new", "modern"]):
        return "modern_minimalist"
    
    return "balanced_mixed"

def recommend_themes(interests: List[str]) -> List[str]:
    """Recommend content themes based on interests"""
    interest_to_theme = {
        "游戏": ["gaming", "review", "commentary"],
        "编程": ["programming", "tutorial", "showcase"],
        "艺术": ["digital_art", "ai_art", "showcase"],
        "技术": ["tech_review", "tutorial", "analytical"],
        "动漫": ["anime", "review", "commentary"]
    }
    
    themes = set()
    for interest in interests:
        for key, theme_list in interest_to_theme.items():
            if key in interest:
                themes.update(theme_list)
    
    return list(themes)[:5]  # Return top 5

def generate_color_palette(username: str) -> List[str]:
    """Generate color palette based on username"""
    # Simple hash-based color generation
    hash_val = hash(username) % 5
    
    palettes = [
        ["#2D142C", "#510A32", "#801336", "#C72C41", "#EE4540"],  # Dark red/purple
        ["#1E1E2E", "#282A36", "#44475A", "#6272A4", "#BD93F9"],  # Dracula theme
        ["#0C0F0A", "#FF206E", "#FBFF12", "#41EAD4", "#FFFFFF"],  # Neon cyberpunk
        ["#222831", "#393E46", "#00ADB5", "#EEEEEE", "#FFD369"],  # Modern dark
        ["#1A1A2E", "#16213E", "#0F3460", "#E94560", "#F9F9F9"]   # Deep blue/red
    ]
    
    return palettes[hash_val]

def generate_recommendations(style_data: Dict) -> List[str]:
    """Generate personalized recommendations"""
    recommendations = []
    
    themes = style_data.get("recommended_content_themes", [])
    if len(themes) > 3:
        recommendations.append("内容主题较多，建议聚焦2-3个核心主题建立专业形象")
    elif len(themes) < 2:
        recommendations.append("内容主题较少，可尝试扩展相关领域内容")
    
    if "dark" in str(style_data.get("username_analysis", {}).get("style_category", "")).lower():
        recommendations.append("黑暗风格用户名适合搭配神秘、深度的内容定位")
    
    if "tech" in str(style_data.get("user_interests", [])):
        recommendations.append("技术兴趣可结合教程、评测、项目展示等多种内容形式")
    
    return recommendations

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
