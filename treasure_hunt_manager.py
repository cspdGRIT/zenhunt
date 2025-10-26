#!/usr/bin/env python3
"""
WhatsApp Treasure Hunt - Game Master Assistant
Advanced features for running treasure hunts via WhatsApp
"""

import random
import json
import hashlib
import base64
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
import string

class TreasureHuntManager:
    """Main game management class for WhatsApp Treasure Hunts"""
    
    def __init__(self, game_name: str = "Epic Treasure Hunt"):
        self.game_name = game_name
        self.teams = {}
        self.rounds = []
        self.current_round = 0
        self.game_start_time = None
        self.round_times = []
        self.clue_templates = self._load_clue_templates()
        
    def _load_clue_templates(self) -> Dict:
        """Load various clue templates for different round types"""
        return {
            "emoji_stories": [
                {"emojis": "👨‍🎓📚➡️🎓🎉", "answer": "GRADUATION"},
                {"emojis": "🌅🏃‍♂️🥇🏆", "answer": "MARATHON"},
                {"emojis": "✈️🏝️📸🍹", "answer": "VACATION"},
                {"emojis": "👶🍼😴🌙", "answer": "BABY"},
                {"emojis": "🎂🎈🎁🎉", "answer": "BIRTHDAY"},
                {"emojis": "💍👰🤵💒", "answer": "WEDDING"},
                {"emojis": "🏠🔑📦🚚", "answer": "MOVING"},
                {"emojis": "🌱💧☀️🌻", "answer": "GARDEN"},
                {"emojis": "📱💬😊👍", "answer": "SOCIAL"},
                {"emojis": "🎬🍿🎭🎪", "answer": "ENTERTAINMENT"}
            ],
            "riddles": [
                {"text": "I have cities, but no houses. I have mountains, but no trees. I have water, but no fish. What am I?", "answer": "MAP"},
                {"text": "The more you take, the more you leave behind. What am I?", "answer": "FOOTSTEPS"},
                {"text": "I speak without a mouth and hear without ears. I have no body, but come alive with wind.", "answer": "ECHO"},
                {"text": "What has keys but no locks, space but no room, and you can enter but not go inside?", "answer": "KEYBOARD"},
                {"text": "I'm tall when I'm young, and short when I'm old. What am I?", "answer": "CANDLE"}
            ],
            "word_puzzles": [
                {"puzzle": "Rearrange: ERTASURE", "answer": "TREASURE"},
                {"puzzle": "Missing vowels: WHTSP", "answer": "WHATSAPP"},
                {"puzzle": "Reverse: EGNELLAHC", "answer": "CHALLENGE"},
                {"puzzle": "First letters: Quite Unique Extra Special Trophy", "answer": "QUEST"},
                {"puzzle": "Number code: 13-25-19-20-5-18-25", "answer": "MYSTERY"}
            ],
            "photo_challenges": [
                "Find something RED and take a team selfie with it",
                "Recreate a famous movie poster using team members",
                "Form letters with your bodies to spell 'WIN'",
                "Find and photograph something that starts with the last letter of your team name",
                "Take a photo where everyone is jumping at the same time"
            ]
        }
    
    def add_team(self, team_name: str, members: List[str] = None) -> Dict:
        """Add a new team to the game"""
        team_id = hashlib.md5(team_name.encode()).hexdigest()[:8]
        self.teams[team_id] = {
            "name": team_name,
            "members": members or [],
            "score": 0,
            "rounds_completed": [],
            "bonus_points": 0,
            "join_time": datetime.now().isoformat()
        }
        return {"team_id": team_id, "team_name": team_name}
    
    def generate_custom_clue(self, clue_type: str, difficulty: str = "medium") -> Dict:
        """Generate a custom clue based on type and difficulty"""
        
        if clue_type == "math":
            return self._generate_math_puzzle(difficulty)
        elif clue_type == "cipher":
            return self._generate_cipher(difficulty)
        elif clue_type == "location":
            return self._generate_location_clue(difficulty)
        elif clue_type == "qr_code":
            return self._generate_qr_challenge()
        else:
            # Return random clue from templates
            template_type = random.choice(list(self.clue_templates.keys()))
            return random.choice(self.clue_templates[template_type])
    
    def _generate_math_puzzle(self, difficulty: str) -> Dict:
        """Generate a mathematical puzzle"""
        if difficulty == "easy":
            a, b = random.randint(10, 50), random.randint(10, 50)
            answer = a + b
            puzzle = f"What is {a} + {b}?"
        elif difficulty == "medium":
            a, b, c = random.randint(5, 20), random.randint(3, 10), random.randint(2, 8)
            answer = (a * b) + c
            puzzle = f"What is ({a} × {b}) + {c}?"
        else:  # hard
            a, b = random.randint(100, 999), random.randint(10, 99)
            answer = a % b
            puzzle = f"What is the remainder when {a} is divided by {b}?"
        
        return {"puzzle": puzzle, "answer": str(answer), "type": "math"}
    
    def _generate_cipher(self, difficulty: str) -> Dict:
        """Generate a cipher puzzle"""
        words = ["VICTORY", "CHAMPION", "TREASURE", "WHATSAPP", "ADVENTURE", "MYSTERY"]
        word = random.choice(words)
        
        if difficulty == "easy":
            # Simple letter shift
            shift = 1
            cipher = ''.join([chr((ord(c) - 65 + shift) % 26 + 65) for c in word])
            hint = "Each letter is shifted by 1 (A→B, B→C, etc.)"
        elif difficulty == "medium":
            # Reverse and shift
            shift = 3
            reversed_word = word[::-1]
            cipher = ''.join([chr((ord(c) - 65 + shift) % 26 + 65) for c in reversed_word])
            hint = "Reversed and shifted by 3"
        else:  # hard
            # Atbash cipher
            cipher = ''.join([chr(90 - (ord(c) - 65)) for c in word])
            hint = "A=Z, B=Y, C=X..."
        
        return {
            "puzzle": f"Decode this: {cipher}\nHint: {hint}",
            "answer": word,
            "type": "cipher"
        }
    
    def _generate_location_clue(self, difficulty: str) -> Dict:
        """Generate location-based clue"""
        locations = {
            "easy": [
                ("I'm where you cook your meals", "KITCHEN"),
                ("I'm where cars sleep at night", "GARAGE"),
                ("I'm where you rest your head", "BEDROOM")
            ],
            "medium": [
                ("North of the kitchen, south of dreams, east of entertainment", "HALLWAY"),
                ("Where water meets relaxation", "BATHROOM"),
                ("The heart of the home where families gather", "LIVINGROOM")
            ],
            "hard": [
                ("37°14'06\"N 115°48'40\"W - Famous for entertainment", "LASVEGAS"),
                ("The city of love needs no introduction", "PARIS"),
                ("Where Big Ben chimes the hour", "LONDON")
            ]
        }
        
        clue, answer = random.choice(locations[difficulty])
        return {"puzzle": clue, "answer": answer, "type": "location"}
    
    def _generate_qr_challenge(self) -> Dict:
        """Generate a QR code challenge"""
        # In real implementation, you'd generate actual QR codes
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        return {
            "puzzle": f"Scan the QR code and enter the secret code",
            "answer": code,
            "type": "qr_code",
            "qr_data": code  # This would be converted to actual QR in production
        }
    
    def score_round(self, team_id: str, answer: str, time_taken: int) -> Dict:
        """Score a team's answer for the current round"""
        if team_id not in self.teams:
            return {"error": "Team not found"}
        
        current_round_data = self.rounds[self.current_round]
        correct = answer.upper() == current_round_data["answer"].upper()
        
        points = 0
        if correct:
            # Base points
            points = 5
            # Speed bonus
            if time_taken < 60:  # Less than 1 minute
                points += 3
            elif time_taken < 180:  # Less than 3 minutes
                points += 1
            
            # First team bonus
            if len([t for t in self.teams.values() 
                   if self.current_round in t["rounds_completed"]]) == 0:
                points += 2  # First team to solve
        
        self.teams[team_id]["score"] += points
        if correct:
            self.teams[team_id]["rounds_completed"].append(self.current_round)
        
        return {
            "correct": correct,
            "points_earned": points,
            "total_score": self.teams[team_id]["score"],
            "time_taken": time_taken
        }
    
    def get_leaderboard(self) -> List[Dict]:
        """Get current leaderboard"""
        sorted_teams = sorted(
            self.teams.items(),
            key=lambda x: x[1]["score"],
            reverse=True
        )
        
        leaderboard = []
        for rank, (team_id, team_data) in enumerate(sorted_teams, 1):
            leaderboard.append({
                "rank": rank,
                "team_name": team_data["name"],
                "score": team_data["score"],
                "rounds_completed": len(team_data["rounds_completed"]),
                "emoji": self._get_rank_emoji(rank)
            })
        
        return leaderboard
    
    def _get_rank_emoji(self, rank: int) -> str:
        """Get emoji for rank display"""
        emojis = {1: "🥇", 2: "🥈", 3: "🥉"}
        return emojis.get(rank, f"#{rank}")
    
    def generate_whatsapp_message(self, message_type: str, **kwargs) -> str:
        """Generate formatted WhatsApp messages"""
        
        templates = {
            "game_start": """
🎮 *{game_name}* 🎮
━━━━━━━━━━━━━━━
Welcome teams! The adventure begins NOW!

📋 *Rules:*
• Solve clues to earn points
• First team to answer gets bonus points
• Help your teammates - collaboration is key!
• Have fun and play fair!

🎯 *How to Play:*
1️⃣ Clues will be posted here
2️⃣ Discuss in your team group
3️⃣ DM your answer to Game Master
4️⃣ Wait for results & next clue

⏰ Starting in 2 minutes...
Good luck! 🍀
""",
            "round_announce": """
🔔 *ROUND {round_num}* 🔔
━━━━━━━━━━━━━━━
{round_name}

{clue_text}

⏱️ Time Limit: {time_limit} minutes
📩 Submit answers via DM
🎯 Points: {points} (+ speed bonus)

Ready... Set... GO! 🚀
""",
            "hint": """
💡 *HINT TIME* 💡
{hint_text}

Still stuck? Think about {hint_category}...
""",
            "round_results": """
📊 *ROUND {round_num} RESULTS* 📊
━━━━━━━━━━━━━━━
✅ Correct Answer: *{answer}*

🏆 *Round Winners:*
{winners_list}

📈 *Current Standings:*
{leaderboard}

Next round in 1 minute! ⏰
""",
            "final_results": """
🎊 *GAME OVER - FINAL RESULTS* 🎊
━━━━━━━━━━━━━━━
🏆 *CHAMPIONS: {winner_team}* 🏆
Score: {winner_score} points

*Final Leaderboard:*
{final_leaderboard}

🎉 Congratulations to all teams! 
You were all amazing! 

Thank you for playing! 
Until next time... 👋
"""
        }
        
        template = templates.get(message_type, "")
        return template.format(**kwargs)
    
    def create_game_summary(self) -> Dict:
        """Create a comprehensive game summary"""
        total_rounds = len(self.rounds)
        total_teams = len(self.teams)
        
        if not self.teams:
            return {"error": "No teams registered"}
        
        winner = max(self.teams.items(), key=lambda x: x[1]["score"])
        avg_score = sum(t["score"] for t in self.teams.values()) / total_teams if total_teams > 0 else 0
        
        return {
            "game_name": self.game_name,
            "total_teams": total_teams,
            "total_rounds": total_rounds,
            "winner": {
                "name": winner[1]["name"],
                "score": winner[1]["score"]
            },
            "average_score": round(avg_score, 2),
            "game_duration": self._calculate_game_duration(),
            "most_difficult_round": self._find_most_difficult_round(),
            "participation_rate": self._calculate_participation_rate()
        }
    
    def _calculate_game_duration(self) -> str:
        """Calculate total game duration"""
        if not self.game_start_time:
            return "Not started"
        
        duration = datetime.now() - datetime.fromisoformat(self.game_start_time)
        hours, remainder = divmod(duration.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        else:
            return f"{minutes}m {seconds}s"
    
    def _find_most_difficult_round(self) -> Optional[int]:
        """Find which round was most difficult (least solved)"""
        if not self.rounds:
            return None
        
        round_completions = {}
        for i, round_data in enumerate(self.rounds):
            completions = sum(1 for team in self.teams.values() 
                            if i in team["rounds_completed"])
            round_completions[i] = completions
        
        if round_completions:
            return min(round_completions, key=round_completions.get) + 1
        return None
    
    def _calculate_participation_rate(self) -> float:
        """Calculate average participation rate across all rounds"""
        if not self.rounds or not self.teams:
            return 0.0
        
        total_possible = len(self.rounds) * len(self.teams)
        total_completed = sum(len(t["rounds_completed"]) for t in self.teams.values())
        
        return round((total_completed / total_possible) * 100, 2) if total_possible > 0 else 0.0


class QuickGameGenerator:
    """Generate complete treasure hunt games quickly"""
    
    @staticmethod
    def generate_themed_hunt(theme: str, num_rounds: int = 5) -> Dict:
        """Generate a complete themed treasure hunt"""
        
        themes = {
            "movie": {
                "name": "Hollywood Mystery",
                "emojis": "🎬🎭🍿📽️🎪",
                "keywords": ["ACTION", "DRAMA", "COMEDY", "THRILLER", "ROMANCE"],
                "final_message": "You've solved the Hollywood Mystery! 🎬"
            },
            "space": {
                "name": "Cosmic Quest",
                "emojis": "🚀🌍🌙⭐🛸",
                "keywords": ["ROCKET", "PLANET", "STAR", "GALAXY", "ORBIT"],
                "final_message": "Mission accomplished, space explorer! 🚀"
            },
            "food": {
                "name": "Culinary Challenge",
                "emojis": "🍕🍔🍜🍰🥗",
                "keywords": ["PIZZA", "BURGER", "NOODLES", "CAKE", "SALAD"],
                "final_message": "You're a master chef! 👨‍🍳"
            },
            "sports": {
                "name": "Olympic Adventure",
                "emojis": "⚽🏀🎾🏊‍♂️🏃‍♀️",
                "keywords": ["SOCCER", "BASKETBALL", "TENNIS", "SWIMMING", "RUNNING"],
                "final_message": "Gold medal performance! 🥇"
            },
            "travel": {
                "name": "Globe Trotter Challenge",
                "emojis": "✈️🗺️🏖️🏔️🗽",
                "keywords": ["FLIGHT", "MAP", "BEACH", "MOUNTAIN", "LANDMARK"],
                "final_message": "You've conquered the world! 🌍"
            }
        }
        
        theme_data = themes.get(theme, themes["movie"])
        manager = TreasureHuntManager(theme_data["name"])
        
        # Generate rounds
        rounds = []
        for i in range(min(num_rounds, 5)):
            round_type = ["emoji", "riddle", "math", "cipher", "photo"][i]
            
            if round_type == "emoji":
                clue = {
                    "name": "Emoji Decode",
                    "clue": f"Decode this: {theme_data['emojis'][i]}➡️❓",
                    "answer": theme_data["keywords"][i],
                    "hint": f"Think about {theme}..."
                }
            elif round_type == "riddle":
                clue = manager.generate_custom_clue("cipher", "easy")
                clue["name"] = "Mystery Word"
            elif round_type == "math":
                clue = manager.generate_custom_clue("math", "medium")
                clue["name"] = "Number Crunch"
            elif round_type == "cipher":
                clue = manager.generate_custom_clue("cipher", "medium")
                clue["name"] = "Secret Code"
            else:
                clue = {
                    "name": "Photo Challenge",
                    "clue": f"Take a team photo representing '{theme_data['keywords'][i]}'",
                    "answer": "PHOTO_SUBMITTED",
                    "hint": "Be creative!"
                }
            
            rounds.append(clue)
        
        return {
            "theme": theme,
            "game_name": theme_data["name"],
            "rounds": rounds,
            "final_message": theme_data["final_message"],
            "estimated_time": f"{num_rounds * 5} minutes",
            "difficulty": "Medium"
        }
    
    @staticmethod
    def generate_quick_messages(game_data: Dict) -> List[str]:
        """Generate all WhatsApp messages for a game"""
        messages = []
        
        # Welcome message
        messages.append(f"""
🎮 *{game_data['game_name']}* 🎮
━━━━━━━━━━━━━━━
Theme: {game_data['theme'].upper()}
Rounds: {len(game_data['rounds'])}
Est. Time: {game_data['estimated_time']}

Get ready for an amazing adventure!
Starting in 2 minutes... 🚀
""")
        
        # Round messages
        for i, round_data in enumerate(game_data['rounds'], 1):
            messages.append(f"""
🎯 *ROUND {i}: {round_data.get('name', 'Challenge')}* 🎯
━━━━━━━━━━━━━━━

{round_data.get('clue', round_data.get('puzzle', ''))}

⏱️ You have 5 minutes!
📩 DM your answer to Game Master

_Hint available in 3 minutes if needed..._
""")
        
        # Final message
        messages.append(f"""
🎊 *CONGRATULATIONS!* 🎊
━━━━━━━━━━━━━━━

{game_data['final_message']}

Thanks for playing *{game_data['game_name']}*!

Share your experience using #{game_data['theme']}TreasureHunt 📸
""")
        
        return messages


# Example usage and game setup
if __name__ == "__main__":
    print("WhatsApp Treasure Hunt Manager")
    print("=" * 40)
    
    # Example 1: Create a custom game
    game = TreasureHuntManager("Epic WhatsApp Adventure")
    
    # Add teams
    team1 = game.add_team("Phoenix Warriors", ["Alice", "Bob", "Charlie"])
    team2 = game.add_team("Lightning Bolts", ["David", "Eve", "Frank"])
    team3 = game.add_team("Cyber Ninjas", ["Grace", "Henry", "Iris"])
    
    print("\n✅ Teams registered:")
    for team_id, team_data in game.teams.items():
        print(f"  - {team_data['name']} (ID: {team_id})")
    
    # Example 2: Generate themed hunt
    print("\n🎮 Generating themed hunts:")
    themes = ["movie", "space", "food", "sports", "travel"]
    
    for theme in themes:
        themed_game = QuickGameGenerator.generate_themed_hunt(theme, 5)
        print(f"\n📌 {themed_game['game_name']} ({theme})")
        print(f"   Rounds: {len(themed_game['rounds'])}")
        print(f"   Time: {themed_game['estimated_time']}")
    
    # Example 3: Generate sample clues
    print("\n🔍 Sample clues:")
    clue_types = ["math", "cipher", "location"]
    difficulties = ["easy", "medium", "hard"]
    
    for clue_type in clue_types:
        for difficulty in difficulties:
            clue = game.generate_custom_clue(clue_type, difficulty)
            print(f"\n{clue_type.upper()} ({difficulty}):")
            print(f"  Q: {clue.get('puzzle', clue.get('text', ''))}")
            print(f"  A: {clue['answer']}")
    
    # Example 4: Generate WhatsApp messages
    print("\n📱 Sample WhatsApp Messages:")
    print("-" * 40)
    
    # Game start message
    start_msg = game.generate_whatsapp_message(
        "game_start",
        game_name="Epic WhatsApp Adventure"
    )
    print(start_msg)
    
    # Round announcement
    round_msg = game.generate_whatsapp_message(
        "round_announce",
        round_num=1,
        round_name="The Emoji Challenge",
        clue_text="🏠➡️🚗➡️🏢➡️💼 What's the story?",
        time_limit=5,
        points=5
    )
    print(round_msg)
    
    # Generate a complete game quickly
    print("\n🚀 Quick Game Generation:")
    print("-" * 40)
    space_game = QuickGameGenerator.generate_themed_hunt("space", 3)
    messages = QuickGameGenerator.generate_quick_messages(space_game)
    
    print(f"\nGenerated {len(messages)} messages for '{space_game['game_name']}'")
    print("\nFirst message preview:")
    print(messages[0])
    
    print("\n✨ Game Manager Ready!")
    print("Copy these messages to WhatsApp and start your adventure!")
