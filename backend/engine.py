import json


def generate_scenes(story: str, total_scenes: int = 4):
    if not story or not story.strip():
        raise ValueError("Story cannot be empty")

    scenes = []

    for number in range(1, total_scenes + 1):
        scenes.append({
            "scene_number": number,
            "duration": 15,
            "visual_prompt": f"Create an original anime scene based on: {story}",
            "camera": "Cinematic camera movement",
            "dialogue": "",
            "audio": {
                "voice": "Hindi",
                "background_music": "Cinematic anime music",
                "sound_effects": []
            }
        })

    return scenes


def export_scenes(scenes):
    return json.dumps(scenes, ensure_ascii=False, indent=2)
