import math
import cv2
import numpy as np

# -------------------------
# Stem Drawing Helper
# -------------------------
def draw_stem(canvas, anchor, size, wind):
    # Anchor is the tip of the stem (where the flower is)
    # The base of the stem is further down
    base_x = int(anchor[0] + math.sin(wind) * size * 0.5)
    base_y = int(anchor[1] + size * 2.5)
    
    mid_x = int(anchor[0] + (base_x - anchor[0]) * 0.5 + math.cos(wind*1.5) * size * 0.3)
    mid_y = int(anchor[1] + (base_y - anchor[1]) * 0.5)
    
    # Quadratic Bezier Curve for stem
    t_vals = np.linspace(0, 1, 20)
    curve = []
    for t in t_vals:
        x = (1-t)**2 * base_x + 2*(1-t)*t * mid_x + t**2 * anchor[0]
        y = (1-t)**2 * base_y + 2*(1-t)*t * mid_y + t**2 * anchor[1]
        curve.append([int(x), int(y)])
    curve_pts = np.array(curve, np.int32).reshape((-1, 1, 2))
    
    # Draw stem (thick, green-ish glow)
    cv2.polylines(canvas, [curve_pts], False, (100, 255, 100), max(2, int(size*0.05)))
    
    # Add 2 leaves
    if len(curve) > 10:
        # Leaf 1 (Leftish)
        l1_pt = curve[14]
        l1_tip = (int(l1_pt[0] - size*0.5 + math.sin(wind)*size*0.1), int(l1_pt[1] - size*0.3))
        cv2.line(canvas, tuple(l1_pt), l1_tip, (100, 255, 100), max(1, int(size*0.03)))
        cv2.circle(canvas, l1_tip, max(2, int(size*0.1)), (50, 200, 50), -1)
        
        # Leaf 2 (Rightish)
        l2_pt = curve[8]
        l2_tip = (int(l2_pt[0] + size*0.6 + math.cos(wind)*size*0.1), int(l2_pt[1] - size*0.2))
        cv2.line(canvas, tuple(l2_pt), l2_tip, (100, 255, 100), max(1, int(size*0.03)))
        cv2.circle(canvas, l2_tip, max(2, int(size*0.1)), (50, 200, 50), -1)

# -------------------------
# Flower Draw Functions
# -------------------------

def draw_poppy(canvas, center, size, bloom, wind):
    num_petals = 6
    draw_stem(canvas, center, size, wind)
    
    # Base colors (BGR)
    cyan = (255, 255, 0) # BGR: cyan
    blue = (255, 100, 0)
    indigo = (130, 0, 75)
    
    # Bloom affects the spread of petals
    spread = 1.0 + (bloom / 100.0) * 0.5
    
    for i in range(num_petals):
        angle_rad = 2 * math.pi * i / num_petals + wind * 0.2
        angle_deg = math.degrees(angle_rad)
        
        # Draw elongated rotated ellipses instead of stacked circles
        for j in range(3): # layered ellipses for the petal
            offset = size * 0.4 * spread + j * size * 0.1
            px = int(center[0] + math.cos(angle_rad) * offset)
            py = int(center[1] + math.sin(angle_rad) * offset)
            
            color = (
                int(cyan[0] * (1 - j/3) + indigo[0] * (j/3)),
                int(cyan[1] * (1 - j/3) + indigo[1] * (j/3)),
                int(cyan[2] * (1 - j/3) + indigo[2] * (j/3))
            )
            
            # width, length (rounder, large petals for Poppy)
            half_length = int(size * (0.6 - j*0.1))
            half_width = int(size * (0.4 - j*0.05))
            
            # Rotate ellipse to align with the petal's angle (pointing outward)
            cv2.ellipse(canvas, (px, py), (half_length, half_width), angle_deg, 0, 360, color, -1)
            
    # Starburst center
    for i in range(12):
        a = 2 * math.pi * i / 12 + wind
        p2 = (int(center[0] + math.cos(a)*size*0.3), int(center[1] + math.sin(a)*size*0.3))
        cv2.line(canvas, center, p2, (0, 0, 0), max(2, int(size*0.05)))
    cv2.circle(canvas, center, max(2, int(size*0.1)), (50, 0, 0), -1)


def draw_peony(canvas, center, size, bloom, wind):
    layers = 4
    petals_per_layer = [8, 10, 12, 14]
    draw_stem(canvas, center, size, wind)
    
    # Colors (BGR)
    magenta = (255, 0, 255)
    pink = (200, 100, 255)
    orange = (0, 150, 255)
    yellow = (0, 255, 255)
    
    spread = 0.5 + (bloom / 100.0) * 0.8
    
    # Draw from outside in
    for l in reversed(range(layers)):
        num_petals = petals_per_layer[l]
        layer_size = size * (0.4 + l * 0.2)
        layer_spread = size * (l * 0.15) * spread
        
        for i in range(num_petals):
            angle_rad = 2 * math.pi * i / num_petals + wind * (0.1 * (l+1)) + (l * 0.2)
            angle_deg = math.degrees(angle_rad)
            
            # Each petal is a cluster of 3 ellipses
            for j in range(3):
                offset = layer_spread + j * size * 0.05
                px = int(center[0] + math.cos(angle_rad) * offset)
                py = int(center[1] + math.sin(angle_rad) * offset)
                
                # Interpolate color from magenta (outside) to yellow/orange (inside)
                t = l / (layers - 1)
                color = (
                    int(magenta[0] * t + yellow[0] * (1-t)),
                    int(magenta[1] * t + yellow[1] * (1-t)),
                    int(magenta[2] * t + yellow[2] * (1-t))
                )
                
                # Wider, softer petals for Peony ruffled layers
                half_length = int(layer_size * (0.8 - j*0.2))
                half_width = int(layer_size * (0.6 - j*0.1))
                
                cv2.ellipse(canvas, (px, py), (half_length, half_width), angle_deg, 0, 360, color, -1)
                
    # Glowing core
    cv2.circle(canvas, center, int(size * 0.25), yellow, -1)
    cv2.circle(canvas, center, int(size * 0.15), (255, 255, 255), -1)


def draw_hibiscus(canvas, center, size, bloom, wind):
    num_petals = 5
    draw_stem(canvas, center, size, wind)
    
    cyan = (255, 255, 0)
    white = (255, 255, 255)
    orange = (0, 165, 255)
    yellow = (0, 255, 255)
    
    spread = 1.0 + (bloom / 100.0) * 0.6
    
    # Petals
    for i in range(num_petals):
        base_angle = 2 * math.pi * i / num_petals + wind * 0.3
        
        # Flowing petals made of 6 overlapping ellipses
        for j in range(6):
            offset = size * 0.3 * spread + j * size * 0.1
            # Curve the petal
            curved_angle = base_angle + j * 0.08 * math.sin(wind)
            
            px = int(center[0] + math.cos(curved_angle) * offset)
            py = int(center[1] + math.sin(curved_angle) * offset)
            
            t = j / 5.0
            color = (
                int(white[0] * (1-t) + cyan[0] * t),
                int(white[1] * (1-t) + cyan[1] * t),
                int(white[2] * (1-t) + cyan[2] * t)
            )
            
            # Long, flowing, pointed petals
            half_length = int(size * (0.8 - j*0.1))
            half_width = int(size * (0.3 - j*0.05))
            
            cv2.ellipse(canvas, (px, py), (half_length, half_width), math.degrees(curved_angle), 0, 360, color, -1)
            
    # Thin radiating stamen
    for i in range(8):
        a = 2 * math.pi * i / 8 + wind * 2
        length = size * 0.6 * spread
        px = int(center[0] + math.cos(a) * length)
        py = int(center[1] + math.sin(a) * length)
        cv2.line(canvas, center, (px, py), yellow, max(1, int(size*0.02)))
        cv2.circle(canvas, (px, py), max(2, int(size*0.04)), orange, -1)
        
    # Center
    cv2.circle(canvas, center, int(size * 0.15), orange, -1)
    cv2.circle(canvas, center, int(size * 0.08), yellow, -1)
