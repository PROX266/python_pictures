import os
import time
from multiprocessing import Pool
from PIL import Image, ImageDraw

INPUT_DIR = "source_images"
OUTPUT_DIR = "processed"


def create_test_images(directory, count=20):
    os.makedirs(directory, exist_ok=True)
    print(f"Генерируем {count} тестовых изображений...")
    for i in range(count):
        img = Image.new("RGB", (2000, 3000), color=(i * 10 % 255, 100, 150))
        draw = ImageDraw.Draw(img)
        draw.text((100, 100), f"Test Image {i}", fill="white")
        img.save(os.path.join(directory, f"img_{i}.jpg"))


def process_image(file_path):
    img = Image.open(file_path)

    img = img.transpose(Image.ROTATE_270)

    img = img.resize((800, 600), Image.LANCZOS)

    img = img.convert("L")

    base_name = os.path.basename(file_path)
    output_path = os.path.join(OUTPUT_DIR, f"out_{base_name}")
    img.save(output_path)


if __name__ == '__main__':
    create_test_images(INPUT_DIR, count=20)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    image_paths = [
        os.path.join(INPUT_DIR, f)
        for f in os.listdir(INPUT_DIR)
        if f.endswith(".jpg")
    ]

    print(f"\nВсего изображений для обработки: {len(image_paths)}")

    print("\nСтарт последовательной обработки...")
    start_time = time.time()

    for path in image_paths:
        process_image(path)

    sequential_time = time.time() - start_time
    print(f"Последовательный режим завершен за: {sequential_time:.4f} сек.")

    for f in os.listdir(OUTPUT_DIR):
        os.remove(os.path.join(OUTPUT_DIR, f))

    print("\nСтарт параллельной обработки...")
    start_time = time.time()

    with Pool() as pool:
        pool.map(process_image, image_paths)

    parallel_time = time.time() - start_time
    print(f"Параллельный режим завершен за: {parallel_time:.4f} сек.")

    print("\n" + "=" * 40)
    print(f"Результаты замеров времени:")
    print(f"Без распараллеливания: {sequential_time:.4f} сек.")
    print(f"С multiprocessing.Pool: {parallel_time:.4f}  сек.")
    efficiency = sequential_time / parallel_time
    print(f"Ускорение работы: в {efficiency:.2f} раз(а)!")
    print("=" * 40)