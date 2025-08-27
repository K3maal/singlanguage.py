import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_drawing = mp.solutions.drawing_utils   

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break   
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            h, w, _ = frame.shape
            lm = [(int(p.x * w), int(p.y * h)) for p in hand.landmark]

            fingers = []
            fingers.append(lm[4][0] < lm[3][0])       # Thumb
            fingers.append(lm[8][1] < lm[6][1])       # Index
            fingers.append(lm[12][1] < lm[10][1])     # Middle
            fingers.append(lm[16][1] < lm[14][1])     # Ring
            fingers.append(lm[20][1] < lm[18][1])     # Pinky

            total = sum(fingers)
            cv2.putText(frame, f"Fingers: {total}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            
        if total == 1:
            cv2.putText(frame, "Hello", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        #elif fingers == [0,1,1,0,0]:
             #cv2.putText(frame, "BIJI KURDISTAN!", (w//2 - 150, h//2),
             #cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,0,255), 3)
   
        elif total == 2:
            cv2.putText(frame, "My name is jan", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        elif total == 3:
            cv2.putText(frame, "I am a Kurd", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        elif total == 4:
            cv2.putText(frame, "I live in thr Netherland ", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)


        
    cv2.imshow("Hand Detection", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or cv2.getWindowProperty("Hand Detection", cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()
























































