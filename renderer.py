import cv2
import numpy as np
from config import BLUR_KERNEL_SIZE, GLOW_BLEND_WEIGHT

def render_scene(frame, draw_flower_func, state, wind):
    h, w, _ = frame.shape
    
    # 1. Create the separate black canvas for the neon glow effect
    black_canvas = np.zeros_like(frame)
    
    # Ensure reasonable size
    draw_size = max(10, state.current_flower_size)
    
    # 2. Draw the currently selected flower onto the black canvas
    draw_flower_func(black_canvas, state.flower_anchor, draw_size, state.current_bloom, wind)
    
    # 3. Gaussian Blur the canvas to create the neon halo
    blurred = cv2.GaussianBlur(black_canvas, BLUR_KERNEL_SIZE, 0)
    
    # 4. Additive blending: combine sharp draw + blurred halo
    neon_layer = cv2.addWeighted(black_canvas, 1.0, blurred, GLOW_BLEND_WEIGHT, 0)
    
    # 5. Blend the neon layer additively onto the original webcam frame
    # Apply np.clip before converting back to uint8 to fix color blowout
    result = frame.astype(np.float32) + neon_layer.astype(np.float32)
    final_frame = np.clip(result, 0, 255).astype(np.uint8)
    
    # 6. Display Instructions (HUD)
    cv2.putText(final_frame, f"Flower: {state.current_flower_index + 1}/{state.num_flowers}", (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(final_frame, f"Size: {int(state.current_flower_size)}", (10, 70), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.putText(final_frame, f"Bloom: {int(state.current_bloom)}", (10, 110), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                
    return final_frame
