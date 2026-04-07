# shared/file_queue.py
import aiofiles
import json
import asyncio
import os
from datetime import datetime
from typing import Optional, List
import uuid


class FileQueue:
    def __init__(self, queue_dir: str = "queues", queue_name: str = "default"):
        self.queue_dir = queue_dir
        self.queue_name = queue_name
        self.queue_path = os.path.join(queue_dir, queue_name)

        # Создаем директорию если нет
        os.makedirs(self.queue_path, exist_ok=True)

    async def put(self, data: dict) -> str:
        """Сохранение данных в файл"""
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}.json"
        filepath = os.path.join(self.queue_path, filename)

        async with aiofiles.open(filepath, 'w', encoding='utf-8') as f:
            await f.write(json.dumps(data, ensure_ascii=False, indent=2))

        return filepath

    async def get(self) -> Optional[dict]:
        """Получение самого старого файла"""
        files = sorted(os.listdir(self.queue_path))

        if not files:
            return None

        oldest_file = files[0]
        filepath = os.path.join(self.queue_path, oldest_file)

        async with aiofiles.open(filepath, 'r', encoding='utf-8') as f:
            content = await f.read()

        # Удаляем файл после чтения
        os.remove(filepath)

        return json.loads(content)

    async def peek(self) -> Optional[dict]:
        """Посмотреть следующий элемент без удаления"""
        files = sorted(os.listdir(self.queue_path))

        if not files:
            return None

        oldest_file = files[0]
        filepath = os.path.join(self.queue_path, oldest_file)

        async with aiofiles.open(filepath, 'r', encoding='utf-8') as f:
            content = await f.read()

        return json.loads(content)

    def size(self) -> int:
        """Количество элементов в очереди"""
        return len(os.listdir(self.queue_path))