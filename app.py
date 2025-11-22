import cv2
import mediapipe as mp
import pygame
import os

# --- 1. Initialize Audio (MP3 Support) ---
pygame.mixer.pre_init(44100, -16, 2, 1024) 
pygame.mixer.init()
pygame.mixer.set_num_channels(16) 

sounds = []
NUM_KEYS = 10
key_labels = ["C4", "C5", "C6", "C7", "C8", "D1", "D2", "D3", "D4", "D5"]

print("Loading Audio Files...")
for i in range(NUM_KEYS):
    filename = f'piano-sounds/note_{i}.mp3'
    if os.path.exists(filename):
        try:
            s = pygame.mixer.Sound(filename)
            s.set_volume(0.8) 
            sounds.append(s)
            print(f"✅ Loaded {filename}")
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            sounds.append(None) 
    else:
        print(f"⚠️ File not found: {filename}")
        sounds.append(None)

# --- 2. Initialize Hand Tracking ---
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

# --- 3. Constants ---
FINGER_TIPS = [8]
key_states = [False] * NUM_KEYS 

cap = cv2.VideoCapture(1)
cap.set(cv2.CAP_PROP_FPS, 60) 
cap.set(3, 1280) 
cap.set(4, 720)

while True:
    success, img = cap.read()
    if not success: break
    h, w, c = img.shape

    # --- DRAW KEYS ---
    key_width = w // NUM_KEYS
    key_height = 250
    key_start_y = 0   
    key_end_y = key_height

    keys_rects = []
    for i in range(NUM_KEYS):
        keys_rects.append([i * key_width, key_start_y, (i + 1) * key_width, key_end_y])

    current_frame_touches = [False] * NUM_KEYS

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    # --- HAND TRACKING ---
    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)
            
            for id in FINGER_TIPS:
                lm = hand_lms.landmark[id]
                cx, cy = int(lm.x * w), int(lm.y * h)
                
                # Visual: Fingertips
                cv2.circle(img, (cx, cy), 8, (255, 0, 255), cv2.FILLED)
                
                # Collision Check
                for i, rect in enumerate(keys_rects):
                    x1, y1, x2, y2 = rect
                    if x1 < cx < x2 and y1 < cy < y2:
                        current_frame_touches[i] = True

    # --- LOGIC & DRAWING ---
    for i in range(NUM_KEYS):
        x1, y1, x2, y2 = keys_rects[i]
        
        if current_frame_touches[i]:
            color = (0, 255, 0)
            cv2.rectangle(img, (x1, y1), (x2, y2), color, -1) # Filled
            
            # --- TRIGGER SOUND ---
            if not key_states[i]:
                if sounds[i] is not None:
                    sounds[i].play()
        else:
            color = (200, 200, 200) 
            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)

        # Label Logic (Fixed)
        text_color = (0, 0, 0) if current_frame_touches[i] else (255, 255, 255)
        cv2.putText(img, key_labels[i], (x1 + 10, y2 - 20), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, text_color, 2)

        # Update state
        key_states[i] = current_frame_touches[i]

    cv2.imshow("MP3 Virtual Piano", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()