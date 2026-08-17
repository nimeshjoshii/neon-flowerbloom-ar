import cv2
import time
import math
import mediapipe as mp

from hand_tracker import HandTracker
from gestures import InteractionState
from flowers import draw_poppy, draw_peony, draw_hibiscus
from renderer import render_scene

def main():
    # 1. Initialization
    tracker = HandTracker()
    
    # Store references to our drawing functions
    flower_funcs = [draw_poppy, draw_peony, draw_hibiscus]
    
    state = InteractionState(num_flowers=len(flower_funcs))
    
    cap = cv2.VideoCapture(0)
    
    print("Starting Modular Neon Glow AR Application...")
    print("Press 'q' or 'ESC' to quit.")
    
    # 2. Main Loop
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        # Flip the frame for mirror-view
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        
        # Extract hand data
        hand_data_list = tracker.process(frame)
        
        # Calculate wind using time
        wind = math.sin(time.time() * 2.0)
        
        # Center of screen as default anchor
        default_anchor = (w // 2, h // 2)
        
        # Update interaction state (cooldown, sizes, bloom, cycling)
        state.update(hand_data_list, default_anchor)
        
        # Render the final composite frame
        current_draw_func = flower_funcs[state.current_flower_index]
        final_frame = render_scene(frame, current_draw_func, state, wind)
        
        # Draw hand landmarks over the flowers
        mp_drawing = mp.solutions.drawing_utils
        mp_hands = mp.solutions.hands
        for hand in hand_data_list:
            mp_drawing.draw_landmarks(final_frame, hand.landmarks, mp_hands.HAND_CONNECTIONS)
        
        # Show result
        cv2.imshow('Modular Neon Glow AR Flowers', final_frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27:
            break
            
    # 3. Cleanup
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
