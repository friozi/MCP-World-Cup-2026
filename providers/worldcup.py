import json
from pathlib import Path
from datetime import date

class WorldCupProvider:
    def __init__(self):
        file= Path(__file__).parent.parent / "data" / "worldcup.json"
        with open(file, encoding="utf-8") as f:
            self.data = json.load(f)
            
    def get_today_matches(self):
        today = date.today().isoformat()
        matches_today = []
        
        for match in self.data["matches"]:
            if match["date"] != today:
                continue
            matches_today.append({
                "home": match["team1"],
                "away": match["team2"],
                "date": match["date"],
                "time": match.get("time"),
                "score": match.get("score"),
                "ground": match.get("ground"),
                "round": match.get("round"),
                "group": match.get("group"),
                "goals_home": match.get("goals1"),
                "goals_away": match.get("goals2"),
            })
            
        return matches_today    
            
        
            
