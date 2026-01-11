import random
import string
import json
import datetime
from dataclasses import dataclass
from typing import List, Dict, Optional
from enum import Enum

class ContentTheme(Enum):
    """Content themes based on personal style analysis"""
    TECH_REVIEW = "tech_review"
    GAMING = "gaming"
    PROGRAMMING = "programming"
    DIGITAL_ART = "digital_art"
    ANIME = "anime"
    CYBERSECURITY = "cybersecurity"
    AI_ART = "ai_art"
    RETRO_TECH = "retro_tech"

class ContentStyle(Enum):
    """Content delivery styles"""
    ANALYTICAL = "analytical"
    HUMOROUS = "humorous"
    TUTORIAL = "tutorial"
    REVIEW = "review"
    COMMENTARY = "commentary"
    SHOWCASE = "showcase"

@dataclass
class BilibiliAccount:
    """Bilibili account structure"""
    uid: str
    username: str
    display_name: str
    description: str
    avatar_url: str
    banner_url: str
    level: int
    coins: int
    experience: int
    followers: int
    following: int
    signature: str
    verified: bool
    join_date: str
    tags: List[str]
    content_themes: List[str]
    
class fcrownariskStyleAnalyzer:
    """Analyzer for fcrownarisk's personal style"""
    
    @staticmethod
    def analyze_style() -> Dict:
        """Based on the nickname 'fcrownarisk', analyze possible style"""
        # 'fcrown' suggests fantasy/crown, 'arisk' suggests risk/edge
        return {
            "primary_themes": [
                "dark fantasy",
                "cyberpunk aesthetics",
                "risk-taking content",
                "edge computing",
                "cryptic symbolism"
            ],
            "color_palette": [
                "#2D142C",  # Dark purple
                "#510A32",  # Deep magenta
                "#801336",  # Wine red
                "#C72C41",  # Crimson
                "#EE4540",  # Bright red
                "#1E1E2E",  # Dark blue
                "#181818",  # Near black
            ],
            "content_characteristics": [
                "mysterious persona",
                "technical depth",
                "philosophical undertones",
                "high-quality production",
                "community interaction"
            ],
            "likely_interests": [
                "dark souls/souls-like games",
                "cyberpunk 2077",
                "programming tutorials",
                "hardware reviews",
                "AI-generated art",
                "retro gaming",
                "cybersecurity"
            ]
        }

class UsernameGenerator:
    """Generate usernames in fcrownarisk's style"""
    
    @staticmethod
    def generate_variant(base: str = "fcrownarisk") -> str:
        """Generate username variants"""
        prefixes = ["cyber_", "dark_", "neon_", "void_", "crypto_", "quantum_", "neo_"]
        suffixes = ["_risk", "_crown", "_void", "_edge", "_core", "_flux", "_shift"]
        
        # Option 1: Add prefix
        if random.random() > 0.5:
            return random.choice(prefixes) + base
        
        # Option 2: Add suffix
        return base + random.choice(suffixes)
    
    @staticmethod
    def generate_related() -> str:
        """Generate related usernames"""
        patterns = [
            ("crown", ["darkcrown", "ironcrown", "crystalcrown", "shadowcrown"]),
            ("risk", ["highrisk", "calculatedrisk", "riskfactor", "riskbound"]),
            ("void", ["voidwalker", "voidheart", "voidedge", "voidcaller"]),
            ("edge", ["bladeedge", "digitledge", "sharpedge", "bleedingedge"])
        ]
        
        theme, words = random.choice(patterns)
        base_word = random.choice(words)
        
        # Add numbers or symbols
        if random.random() > 0.7:
            return f"{base_word}_{random.randint(100, 999)}"
        elif random.random() > 0.5:
            symbols = ["_", ".", "-", "x"]
            return f"{base_word}{random.choice(symbols)}{random.choice(string.ascii_lowercase)}"
        
        return base_word

class ProfileGenerator:
    """Generate complete Bilibili profile"""
    
    def __init__(self):
        self.style = fcrownariskStyleAnalyzer.analyze_style()
        
    def generate_display_name(self) -> str:
        """Generate a display name"""
        adjectives = ["Dark", "Void", "Cyber", "Neon", "Crystal", "Shadow", "Digital"]
        nouns = ["Crown", "Risk", "Edge", "Walker", "Heart", "Flux", "Shift"]
        titles = ["Architect", "Wanderer", "Analyst", "Creator", "Explorer", "Hunter"]
        
        name_type = random.choice(["adjective_noun", "name_title", "single_word"])
        
        if name_type == "adjective_noun":
            return f"{random.choice(adjectives)}{random.choice(nouns)}"
        elif name_type == "name_title":
            name = random.choice([self.generate_single_word(), UsernameGenerator.generate_related()])
            return f"{name} • {random.choice(titles)}"
        else:
            return self.generate_single_word()
    
    def generate_single_word(self) -> str:
        """Generate a single-word username"""
        words = [
            "Obscura", "Nexus", "Aeterna", "Umbra", "Lumina", 
            "Cognita", "Arcanum", "Synthex", "Vexia", "Kryos"
        ]
        return random.choice(words)
    
    def generate_signature(self) -> str:
        """Generate profile signature"""
        signatures = [
            "探索未知的边界 | Exploring unknown boundaries",
            "代码与美学的融合 | Where code meets aesthetics",
            "在虚拟与现实之间游走 | Wandering between virtual and reality",
            "追求极致的技术与艺术 | Pursuing ultimate technology and art",
            "黑暗中的光芒最耀眼 | The brightest light shines in darkness",
            "风险与回报的舞者 | Dancer of risk and reward"
        ]
        return random.choice(signatures)
    
    def generate_description(self) -> str:
        """Generate profile description"""
        templates = [
            """🎮 硬核玩家 | 💻 技术爱好者 | 🎨 数字艺术探索者
            专注于游戏解析、技术教程与创意内容制作
            每周更新，欢迎关注与互动！
            
            🔧 技术栈: Python | C++ | Unity | Blender
            🎯 当前项目: {project}
            
            {quote}""",
            
            """🌌 数字世界漫游者
            分享游戏攻略、编程技巧与数字艺术创作
            相信技术可以创造美
            
            ⚡ 近期关注: {interest}
            🛠️ 正在学习: {learning}
            
            "代码如诗，艺术如风" - 我的创作哲学""",
            
            """⚔️ 冒险从未停止
            从黑暗之魂到赛博朋克，探索每个世界的深度
            技术、游戏、艺术的交汇点
            
            🎬 内容类型: {content_types}
            📅 直播时间: 周末20:00-23:00
            
            一起探索数字世界的无限可能！"""
        ]
        
        projects = [
            "AI生成艺术研究", "独立游戏开发", "技术教程系列",
            "复古游戏分析", "硬件评测数据库", "创意编程工具"
        ]
        
        quotes = [
            "在限制中寻找自由，在规则中创造美",
            "每个bug都是一次学习的机会",
            "技术是画笔，想象力是颜料",
            "游戏不仅是娱乐，更是艺术形式",
            "代码背后是逻辑，逻辑背后是哲学"
        ]
        
        interests = [
            "生成式AI", "虚幻引擎5", "区块链艺术", "神经科学", "量子计算"
        ]
        
        learnings = [
            "机器学习", "计算机图形学", "游戏设计原理", "数字绘画", "音效设计"
        ]
        
        content_types = [
            "游戏攻略", "技术教程", "创意展示", "深度分析", "直播实况"
        ]
        
        template = random.choice(templates)
        return template.format(
            project=random.choice(projects),
            quote=random.choice(quotes),
            interest=random.choice(interests),
            learning=random.choice(learnings),
            content_types=" | ".join(random.sample(content_types, 3))
        )
    
    def generate_avatar_url(self) -> str:
        """Generate avatar URL (simulated)"""
        styles = [
            "cyberpunk", "fantasy", "abstract", "geometric", "minimalist",
            "glitch", "pixelart", "anime", "realistic", "silhouette"
        ]
        
        colors = self.style["color_palette"][:3]
        color = random.choice(colors).replace("#", "")
        style = random.choice(styles)
        
        # Simulated avatar generation service
        return f"https://avatar.bilibili.com/{style}/{color}/fcrownarisk_{random.randint(1000, 9999)}.png"
    
    def generate_banner_url(self) -> str:
        """Generate banner URL"""
        themes = [
            "digital_landscape", "abstract_waves", "tech_grid",
            "fantasy_city", "neon_nights", "circuit_board",
            "star_field", "data_flow", "cyber_city"
        ]
        
        theme = random.choice(themes)
        return f"https://banner.bilibili.com/{theme}/dark/{random.randint(1, 50)}.jpg"
    
    def generate_tags(self) -> List[str]:
        """Generate profile tags"""
        base_tags = [
            "技术宅", "游戏玩家", "创意制作", "数字艺术",
            "编程", "硬核", "深度分析", "独立开发"
        ]
        
        personal_tags = [
            "黑暗幻想", "赛博美学", "风险偏好", "哲学思考",
            "极致追求", "神秘主义", "未来主义"
        ]
        
        content_tags = [
            "教程", "攻略", "评测", "直播", "VLOG",
            "音乐", "动画", "编程", "设计", "思考"
        ]
        
        # Select 5-8 tags total
        num_tags = random.randint(5, 8)
        all_tags = base_tags + personal_tags + content_tags
        return random.sample(all_tags, num_tags)
    
    def generate_content_themes(self) -> List[str]:
        """Generate content themes"""
        themes = [theme.value for theme in ContentTheme]
        num_themes = random.randint(2, 4)
        return random.sample(themes, num_themes)

class VideoContentGenerator:
    """Generate video content ideas in fcrownarisk's style"""
    
    def __init__(self):
        self.style_analyzer = fcrownariskStyleAnalyzer()
    
    def generate_video_ideas(self, count: int = 10) -> List[Dict]:
        """Generate video content ideas"""
        ideas = []
        
        templates = [
            {
                "title": "深入解析{game}：{aspect}的哲学思考",
                "description": "不只是游戏攻略，更是对{concept}的深度探讨。",
                "duration": "15-20分钟",
                "difficulty": "中等"
            },
            {
                "title": "{tech}从入门到放弃？不，到精通！",
                "description": "手把手教你掌握{tech}，避开我踩过的所有坑。",
                "duration": "25-30分钟",
                "difficulty": "初学者友好"
            },
            {
                "title": "当{art_form}遇见{technology}：创新实验",
                "description": "探索{art_form}与{technology}结合的可能性。",
                "duration": "10-15分钟",
                "difficulty": "创意向"
            },
            {
                "title": "黑暗中的{subject}：{theme}分析",
                "description": "在黑暗美学视角下重新审视{subject}。",
                "duration": "20-25分钟",
                "difficulty": "深度分析"
            },
            {
                "title": "风险计算：在{field}中如何做出最优决策？",
                "description": "用数学模型和逻辑分析{field}中的风险与回报。",
                "duration": "18-22分钟",
                "difficulty": "硬核"
            }
        ]
        
        # Data pools
        games = ["黑暗之魂3", "只狼", "赛博朋克2077", "艾尔登法环", "空洞骑士", "哈迪斯"]
        aspects = ["死亡机制", "叙事结构", "战斗系统", "世界观构建", "角色设计"]
        concepts = ["苦难与成长", "循环与突破", "人性与神性", "自由与命运"]
        techs = ["Python自动化", "Unity Shader", "AI绘画", "区块链技术", "机器学习"]
        art_forms = ["像素艺术", "生成艺术", "数字绘画", "3D建模", "音乐可视化"]
        technologies = ["神经网络", "物理引擎", "区块链", "量子计算"]
        subjects = ["游戏设计", "代码架构", "艺术创作", "投资策略"]
        themes = ["美学价值", "心理学原理", "经济学逻辑", "哲学意义"]
        fields = ["游戏开发", "投资理财", "职业规划", "创意项目"]
        
        for _ in range(count):
            template = random.choice(templates)
            title = template["title"].format(
                game=random.choice(games),
                aspect=random.choice(aspects),
                tech=random.choice(techs),
                art_form=random.choice(art_forms),
                technology=random.choice(technologies),
                subject=random.choice(subjects),
                theme=random.choice(themes),
                field=random.choice(fields)
            )
            
            description = template["description"].format(
                concept=random.choice(concepts),
                tech=random.choice(techs),
                art_form=random.choice(art_forms),
                technology=random.choice(technologies),
                subject=random.choice(subjects)
            )
            
            # Add more details to description
            details = [
                f"\n\n📊 本期内容包含：",
                f"• {random.choice(['数据可视化', '代码演示', '实际案例'])}",
                f"• {random.choice(['历史背景', '技术原理', '美学分析'])}",
                f"• {random.choice(['个人见解', '社区讨论', '未来展望'])}",
                f"\n🎯 适合人群：{random.choice(['技术爱好者', '游戏玩家', '艺术创作者', '深度思考者'])}",
                f"\n💬 欢迎在评论区分享你的看法！"
            ]
            
            full_description = description + "".join(details)
            
            ideas.append({
                "title": title,
                "description": full_description,
                "duration": template["duration"],
                "difficulty": template["difficulty"],
                "estimated_views": random.randint(5000, 50000),
                "tags": self._generate_video_tags(),
                "style": random.choice([style.value for style in ContentStyle]),
                "thumbnail_idea": self._generate_thumbnail_idea()
            })
        
        return ideas
    
    def _generate_video_tags(self) -> List[str]:
        """Generate video tags"""
        tag_categories = {
            "游戏": ["攻略", "解析", "实况", "速通", "剧情", "技巧"],
            "技术": ["教程", "编程", "开发", "算法", "硬件", "软件"],
            "艺术": ["创作", "设计", "审美", "色彩", "构图", "风格"],
            "主题": ["深度", "硬核", "哲学", "心理", "经济", "社会"]
        }
        
        tags = []
        for category, sub_tags in tag_categories.items():
            if random.random() > 0.3:  # 70% chance to include each category
                tags.append(category)
                tags.extend(random.sample(sub_tags, random.randint(1, 2)))
        
        return random.sample(tags, min(10, len(tags)))  # Max 10 tags
    
    def _generate_thumbnail_idea(self) -> str:
        """Generate thumbnail design idea"""
        elements = [
            "暗色背景 + 霓虹文字",
            "游戏角色 + 数据可视化元素",
            "代码片段 + 艺术叠加",
            "对比强烈的色彩分割",
            "glitch艺术效果",
            "几何图形 + 主题元素",
            "人物剪影 + 发光边缘",
            "破碎效果 + 重组元素"
        ]
        
        styles = [
            "简约现代风", "赛博朋克风", "黑暗奇幻风",
            "科技感", "抽象艺术", "极简主义"
        ]
        
        return f"{random.choice(elements)} | {random.choice(styles)}风格"

class BilibiliAccountGenerator:
    """Main generator for Bilibili accounts"""
    
    def __init__(self):
        self.profile_gen = ProfileGenerator()
        self.content_gen = VideoContentGenerator()
        self.counter = 10000
        
    def generate_account(self) -> BilibiliAccount:
        """Generate a complete Bilibili account"""
        self.counter += 1
        
        # Generate UID (simulating Bilibili's 8-digit UID)
        uid = str(10000000 + self.counter)
        
        # Generate username variants
        username = UsernameGenerator.generate_variant()
        
        # Generate display name
        display_name = self.profile_gen.generate_display_name()
        
        # Generate other profile details
        description = self.profile_gen.generate_description()
        signature = self.profile_gen.generate_signature()
        avatar_url = self.profile_gen.generate_avatar_url()
        banner_url = self.profile_gen.generate_banner_url()
        tags = self.profile_gen.generate_tags()
        content_themes = self.profile_gen.generate_content_themes()
        
        # Generate stats
        level = random.randint(3, 6)  # Most active users are level 3-6
        coins = random.randint(100, 5000)
        experience = random.randint(1000, 50000)
        followers = random.randint(100, 10000)
        following = random.randint(50, 500)
        
        # Generate join date (within last 1-3 years)
        days_ago = random.randint(365, 1095)
        join_date = (datetime.datetime.now() - datetime.timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        # 10% chance to be verified
        verified = random.random() > 0.9
        
        return BilibiliAccount(
            uid=uid,
            username=username,
            display_name=display_name,
            description=description,
            avatar_url=avatar_url,
            banner_url=banner_url,
            level=level,
            coins=coins,
            experience=experience,
            followers=followers,
            following=following,
            signature=signature,
            verified=verified,
            join_date=join_date,
            tags=tags,
            content_themes=content_themes
        )
    
    def generate_content_schedule(self, weeks: int = 4) -> Dict:
        """Generate content schedule for upcoming weeks"""
        schedule = {}
        
        for week in range(1, weeks + 1):
            week_schedule = []
            days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
            
            # Determine upload days (3-5 days per week)
            upload_days = random.sample(days, random.randint(3, 5))
            
            for day in upload_days:
                # Generate video idea for this day
                video_idea = self.content_gen.generate_video_ideas(1)[0]
                
                # Determine upload time (evening hours are popular)
                hour = random.choice([19, 20, 21, 22])
                minute = random.choice([0, 15, 30, 45])
                
                week_schedule.append({
                    "day": day,
                    "time": f"{hour:02d}:{minute:02d}",
                    "video": video_idea,
                    "type": random.choice(["常规更新", "特别企划", "直播预告", "社区互动"])
                })
            
            schedule[f"第{week}周"] = week_schedule
        
        return schedule
    
    def generate_channel_analysis(self) -> Dict:
        """Generate channel growth analysis and strategy"""
        return {
            "target_audience": {
                "age_range": "18-30岁",
                "interests": self.profile_gen.style["likely_interests"],
                "platform_behavior": ["深度内容消费者", "社区参与者", "技术爱好者"]
            },
            "content_strategy": {
                "pillar_content": [
                    "每周技术教程",
                    "游戏深度解析",
                    "创意项目展示"
                ],
                "format_distribution": {
                    "教学视频": "40%",
                    "游戏实况/解析": "30%",
                    "创意/艺术展示": "20%",
                    "直播互动": "10%"
                },
                "style_characteristics": self.profile_gen.style["content_characteristics"]
            },
            "growth_tactics": [
                "与同领域UP主联动合作",
                "参与B站官方活动",
                "建立粉丝社群（QQ群/微信群）",
                "制作系列内容增加粘性",
                "优化封面和标题吸引点击"
            ],
            "monetization_options": [
                "创作激励计划",
                "充电计划",
                "品牌合作推广",
                "直播打赏",
                "周边商品开发"
            ],
            "risk_factors": [
                "内容同质化竞争",
                "算法变化影响推荐",
                "创作瓶颈期",
                "社区管理压力"
            ]
        }

def main():
    """Main function to demonstrate the generator"""
    print("=" * 60)
    print("fcrownarisk风格B站账号生成器")
    print("=" * 60)
    
    generator = BilibiliAccountGenerator()
    
    # Generate account
    print("\n🎮 生成B站账号信息：")
    print("-" * 40)
    
    account = generator.generate_account()
    
    print(f"UID: {account.uid}")
    print(f"用户名: {account.username}")
    print(f"显示名称: {account.display_name}")
    print(f"等级: LV{account.level}")
    print(f"粉丝: {account.followers}")
    print(f"硬币: {account.coins}")
    print(f"签名: {account.signature}")
    print(f"加入时间: {account.join_date}")
    print(f"认证: {'✅ 已认证' if account.verified else '⭕ 未认证'}")
    print(f"标签: {', '.join(account.tags)}")
    print(f"内容主题: {', '.join(account.content_themes)}")
    
    # Generate video ideas
    print("\n🎬 视频内容创意：")
    print("-" * 40)
    
    video_ideas = generator.content_gen.generate_video_ideas(3)
    for i, idea in enumerate(video_ideas, 1):
        print(f"\n{i}. {idea['title']}")
        print(f"   时长: {idea['duration']} | 难度: {idea['difficulty']}")
        print(f"   风格: {idea['style']}")
        print(f"   预估播放: {idea['estimated_views']}")
        print(f"   缩略图创意: {idea['thumbnail_idea']}")
    
    # Generate content schedule
    print("\n📅 内容发布计划（示例）：")
    print("-" * 40)
    
    schedule = generator.generate_content_schedule(1)
    for week, days in schedule.items():
        print(f"\n{week}:")
        for item in days:
            print(f"  {item['day']} {item['time']} - {item['type']}")
            print(f"    标题: {item['video']['title']}")
    
    # Generate channel analysis
    print("\n📊 频道分析与策略：")
    print("-" * 40)
    
    analysis = generator.generate_channel_analysis()
    print(f"目标观众: {analysis['target_audience']['age_range']}")
    print(f"核心内容支柱:")
    for content in analysis['content_strategy']['pillar_content']:
        print(f"  • {content}")
    
    # Export to JSON
    export_data = {
        "account_info": {
            "uid": account.uid,
            "username": account.username,
            "display_name": account.display_name,
            "description": account.description,
            "signature": account.signature,
            "level": account.level,
            "stats": {
                "followers": account.followers,
                "following": account.following,
                "coins": account.coins,
                "experience": account.experience
            },
            "visuals": {
                "avatar_url": account.avatar_url,
                "banner_url": account.banner_url,
                "color_palette": generator.profile_gen.style["color_palette"]
            },
            "metadata": {
                "tags": account.tags,
                "content_themes": account.content_themes,
                "verified": account.verified,
                "join_date": account.join_date
            }
        },
        "content_ideas": video_ideas,
        "style_analysis": generator.profile_gen.style,
        "growth_strategy": analysis
    }
    
    with open("fcrownarisk_bilibili_account.json", "w", encoding="utf-8") as f:
        json.dump(export_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ 账号信息已保存到: fcrownarisk_bilibili_account.json")
    
    # Additional style variants
    print("\n🎨 风格变体用户名推荐：")
    print("-" * 40)
    
    variants = []
    for _ in range(5):
        variants.append(UsernameGenerator.generate_related())
    
    for i, variant in enumerate(variants, 1):
        print(f"{i}. {variant}")
    
    print("\n" + "=" * 60)
    print("生成完成！根据fcrownarisk风格创建的B站账号模板已就绪。")
    print("=" * 60)

if __name__ == "__main__":
    main()