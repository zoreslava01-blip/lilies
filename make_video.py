import math
import imageio.v2 as imageio
import numpy as np
import pygame

import lily_bouquet as lb

def export_video():
    pygame.init()
    painter = lb.Painter(lb.WIDTH, lb.HEIGHT)
    
    # 120 кадрів = повний оберт на 360° (по 3° за кадр), плавно й легко для ТГ
    frames_count = 120
    fps = 30
    output_file = "bouquet.mp4"

    writer = imageio.get_writer(
        output_file,
        fps=fps,
        codec="libx264",
        pixelformat="yuv420p",
        output_params=["-movflags", "+faststart"],
        quality=8,
    )
    print(f"Рендеримо {frames_count} кадрів у {output_file}...")

    try:
        for frame in range(frames_count):
            turn = (lb.TURN + frame * (360.0 / frames_count)) % 360.0
            wing_angle = lb.BUTTERFLY_WINGS + 28.0 * math.sin(frame * 0.25)
            surface, _ = painter.draw(turn, wing_angle)

            # Конвертуємо Pygame Surface у масив для відео
            arr = pygame.surfarray.array3d(surface).transpose(1, 0, 2)
            writer.append_data(arr)

            if (frame + 1) % 20 == 0:
                print(f"Готово {frame + 1}/{frames_count} кадрів")
    finally:
        writer.close()
        painter.scene.pool.shutdown(wait=False)
        pygame.quit()

    print("Готово! Файл bouquet.mp4 збережено.")

if __name__ == "__main__":
    export_video()