import json
import aiofiles
import asyncio


async def get_player_data():
  async with aiofiles.open("player.json", "r", encoding="utf-8") as file:
    content = await file.read()


    if not content.strip():
      return {}

    return json.loads(content)


file_lock = asyncio.Lock()

async def dump_player_data(data):
    json_data = json.dumps(data, ensure_ascii=False, indent=4)
    async with file_lock:  # Защита от одновременной записи
        async with aiofiles.open("player.json", "w", encoding="utf-8") as f:
            await f.write(json_data)
    
async def get_user_by_id(user_id: int | str):
    user_id_str = str(user_id)
    async with aiofiles.open("player.json", "r", encoding="utf-8") as file:
        content = await file.read()
        if not content.strip():
            return None
        
        data = json.loads(content)
        
        return data.get(user_id_str, None)
    
async def tumbler_game_status(status: str, id : str | int): 
  str_user_id = str(id)
  data = await get_player_data()
  if str_user_id in data:
    data[str_user_id]['game_status'] = str(status)
    
    await dump_player_data(data=data)
    
    return True
  return False 

async def get_word_data():
  async with aiofiles.open("words.json", "r", encoding="utf-8") as file:
    content = await file.read()

    return json.loads(content)