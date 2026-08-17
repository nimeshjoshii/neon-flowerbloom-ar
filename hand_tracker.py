import cv2
import mediapipe as mp
import math

class HandData:
    def __init__(self, label, distance, index_pos, landmarks):
        self.label = label
        self.distance = distance
        self.index_pos = index_pos
        self.landmarks = landmarks

class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        
    def process(self, frame):
        """
        Process the BGR frame and return a list of HandData.
        Frame should already be flipped if mirror-view is desired.
        """
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        hand_data_list = []
        
        if results.multi_hand_landmarks and results.multi_handedness:
            for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
                label = handedness.classification[0].label
                
                thumb_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP]
                index_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
                
                thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
                index_x, index_y = int(index_tip.x * w), int(index_tip.y * h)
                
                distance = math.hypot(index_x - thumb_x, index_y - thumb_y)
                
                hand_data_list.append(HandData(
                    label=label,
                    distance=distance,
                    index_pos=(index_x, index_y),
                    landmarks=hand_landmarks
                ))
                
        return hand_data_list
