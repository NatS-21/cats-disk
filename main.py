import json
import logging
import time

from YaDiskClient import YaDiskClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

if __name__ == '__main__':
    text = input("Введите подпись: ")
    token = input("Введите auth token: ")

    folder_path = "disk:/FPY-140"

    client = YaDiskClient(token)

    logger.info(f"Создается папка на Яндекс Диске: {folder_path}")
    client.mkdir(folder_path)

    cat_url = f"https://cataas.com/cat/says/{text}"
    dest_path = f"{folder_path}/{text}.jpeg"
    logger.info(f"Картинка сохраняется на Яндекс Диск..")
    href = client.upload_by_url(cat_url, dest_path)

    time.sleep(5)
    logger.info(f"Получаем данные о картинке..")
    meta = client.get_meta(dest_path, fields="name,path,size")
    size = int(meta.get("size", 0))
    meta["path"] = href
    logger.info(f"Данные о картинке сохраняются в JSON")

    json_file_name = f"jsons/{text}.json"
    with open(json_file_name, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    logger.info(f"Данные о картинке сохранены в {json_file_name}")

