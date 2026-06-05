import cv2 as cv
import mediapipe as mp
import pygame as py
import time
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cap = cv.VideoCapture(0)

py.mixer.init()

cooldown = 0.25

last_snare_time = 0
last_cymbal_time = 0
last_kick_time = 0
last_hihat_time = 0

snare_sound = py.mixer.Sound("snare.wav")
cymbal_sound = py.mixer.Sound("cymbal.wav")
kick_sound = py.mixer.Sound("kick.wav")
hihat_sound = py.mixer.Sound("hihat.wav")

snare_icon = cv.imread("snare.png", cv.IMREAD_UNCHANGED)
cymbal_icon = cv.imread("cymbal.png", cv.IMREAD_UNCHANGED)
kick_icon = cv.imread("kick.png", cv.IMREAD_UNCHANGED)
hihat_icon = cv.imread("hihat.png", cv.IMREAD_UNCHANGED)

prev_depth_left = None
prev_depth_right = None
depth_threshold = 0.025

cv.namedWindow("AirDrum", cv.WINDOW_NORMAL)
cv.setWindowProperty(
    "AirDrum",
    cv.WND_PROP_FULLSCREEN,
    cv.WINDOW_FULLSCREEN
)

def overlay_png(background, overlay, x, y, size=(120,120)):
    overlay = cv.resize(overlay, size)

    h, w = overlay.shape[:2]

    if overlay.shape[2] < 4:
        return

    overlay_rgb = overlay[:, :, :3]
    overlay_alpha = overlay[:, :, 3] / 255.0

    if y + h > background.shape[0] or x + w > background.shape[1]:
        return

    roi = background[y:y+h, x:x+w]

    for c in range(3):
        roi[:, :, c] = (
            overlay_alpha * overlay_rgb[:, :, c] +
            (1 - overlay_alpha) * roi[:, :, c]
        )

with mp_hands.Hands(max_num_hands=2,min_detection_confidence=0.7,min_tracking_confidence=0.7) as hands:
    while True:
        success, frame = cap.read()
        if not success:
            break
        frame = cv.flip(frame, 1)
        frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)
        cv.line(frame,(0,240),(640,240),(255,255,255),2)
        cv.line(frame,(320,0),(320,480),(255,255,255),2)

        overlay_png(frame, hihat_icon, 40, 40)
        overlay_png(frame, kick_icon, 440, 40)
        overlay_png(frame, cymbal_icon, 40, 280)
        overlay_png(frame, snare_icon, 440, 280)
        
        current_time = time.time()

        if results.multi_hand_landmarks:

            for hand_no, hand_landmarks in enumerate(results.multi_hand_landmarks):
                hand_label = results.multi_handedness[hand_no].classification[0].label
                h, w, c = frame.shape
                landmarks = []
                for lm in hand_landmarks.landmark:
                    landmarks.append((int(lm.x * w), int(lm.y * h),lm.z))
                x, y = landmarks[8][0],landmarks[8][1]
                depth = -landmarks[8][2]

                if hand_label == "Left":
                    if prev_depth_left is not None:
                        depth_change  = (depth-prev_depth_left)
                    else:
                        depth_change = 0
                    prev_depth_left = depth
                else:
                    if prev_depth_right is not None:
                        depth_change = (depth-prev_depth_right)
                    else:
                        depth_change = 0
                    prev_depth_right = depth

                if depth_change > depth_threshold and x>320 and y>240:
                    if current_time - last_snare_time > cooldown:
                        snare_sound.play()
                        last_snare_time = current_time
                        cv.rectangle(frame,(320,240),(640,480),(0,165,255),-1)

                if depth_change > depth_threshold and x>320 and y<240:
                    if current_time - last_kick_time > cooldown:
                        kick_sound.play()
                        last_kick_time = current_time
                        cv.rectangle(frame,(320,0),(640,240),(0,165,255),-1)

                if depth_change > depth_threshold and x<320 and y>240:
                    if current_time - last_cymbal_time > cooldown:
                        cymbal_sound.play()
                        last_cymbal_time = current_time
                        cv.rectangle(frame,(0,240),(320,480),(0,165,255),-1)
                        
                if depth_change > depth_threshold and x<320 and y<240:
                    if current_time - last_hihat_time > cooldown:
                        hihat_sound.play()
                        last_hihat_time = current_time
                        cv.rectangle(frame,(0,0),(320,240),(0,165,255),-1)

                # if hand_label == "Right":
                #     color = (0, 255, 0)   # Green
                # else:
                #     color = (255, 0, 0)   # Blue
                
                # lxcord = str(int(lm.x * w))
                # lycord = str(int(lm.y * h))
                # lzcord = str(f"{depth:.2f}")
                
                # coords = lxcord+" "+lycord+" "+lzcord
                
                cv.circle(frame, (x, y),10,(255,255,255),-1)
                cv.circle(frame, (x, y),8,(0,0,255), -1)
                # cv.putText(frame,coords,(x-20,y-50),cv.FONT_HERSHEY_COMPLEX,1,(0,0,0))
        cv.imshow("AirDrum", frame)
        if cv.waitKey(1) & 0xFF == ord('q'):
            break
cap.release()
cv.destroyAllWindows()