import cv2
import numpy as np
from pyzbar.pyzbar import decode

print("Программа запущена!")
print("Покажите камере QR-код. Нажмите 'q' для выхода.")

# Открываем камеру (0 - встроенная, 1 - внешняя)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Ошибка: камера не найдена!")
    print("Попробуйте изменить 0 на 1 в строке cap = cv2.VideoCapture(1)")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Не удалось получить кадр")
        break
    
    # Ищем QR-коды
    qr_codes = decode(frame)
    
    for qr in qr_codes:
        text = qr.data.decode('utf-8')
        
        # Рисуем рамку
        points = qr.polygon
        if len(points) == 4:
            pts = [(p.x, p.y) for p in points]
            cv2.polylines(frame, [np.array(pts)], True, (0, 255, 0), 2)
        
        # Пишем текст
        cv2.putText(frame, text, (qr.rect.left, qr.rect.top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        print(f"Найден QR-код: {text}")
    
    cv2.imshow("QR Scanner", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("Программа завершена")