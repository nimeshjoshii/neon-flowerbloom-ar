from config import PINCH_THRESHOLD, PINCH_COOLDOWN_FRAMES, EMA_ALPHA

class InteractionState:
    def __init__(self, num_flowers):
        self.num_flowers = num_flowers
        self.current_flower_index = 0
        self.current_flower_size = 50.0
        self.current_bloom = 50.0
        self.left_pinch_cooldown = 0
        self.flower_anchor = None

    def update(self, hand_data_list, default_anchor):
        if self.left_pinch_cooldown > 0:
            self.left_pinch_cooldown -= 1
            
        self.flower_anchor = None
        
        for hand in hand_data_list:
            if hand.label == 'Right':
                # Real-life LEFT hand (due to flip)
                # Analog Bloom Mapping
                target_bloom = min(100.0, max(0.0, hand.distance - 20))
                self.current_bloom = (EMA_ALPHA * target_bloom) + ((1 - EMA_ALPHA) * self.current_bloom)
                
                # Digital Switch Mapping
                if hand.distance < PINCH_THRESHOLD and self.left_pinch_cooldown == 0:
                    self.current_flower_index = (self.current_flower_index + 1) % self.num_flowers
                    self.left_pinch_cooldown = PINCH_COOLDOWN_FRAMES
                    
            elif hand.label == 'Left':
                # Real-life RIGHT hand (due to flip)
                # Analog Size Mapping
                self.current_flower_size = (EMA_ALPHA * hand.distance) + ((1 - EMA_ALPHA) * self.current_flower_size)
                self.flower_anchor = hand.index_pos
                
        if self.flower_anchor is None:
            self.flower_anchor = default_anchor
            
        self.current_flower_size = max(10.0, self.current_flower_size)
