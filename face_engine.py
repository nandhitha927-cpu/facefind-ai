import face_recognition
import numpy as np
import cv2
from typing import List, Tuple

def load_image(image_path: str) -> np.ndarray:
    """Load an image file as a NumPy array (RGB)."""
    # OpenCV loads as BGR; convert to RGB
    image_bgr = cv2.imread(image_path)
    if image_bgr is None:
        raise ValueError(f"Image not found or unable to read: {image_path}")
    return cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

def detect_face(image: np.ndarray) -> Tuple[np.ndarray, Tuple[int, int, int, int]]:
    """Detect the first face in an image and return the cropped face region and its bounding box.
    Returns (face_image, (top, right, bottom, left))."""
    locations = face_recognition.face_locations(image)
    if not locations:
        raise ValueError("No face detected in the image.")
    # Use the first detected face
    top, right, bottom, left = locations[0]
    face_image = image[top:bottom, left:right]
    return face_image, (top, right, bottom, left)

def encode_face(image: np.ndarray) -> np.ndarray:
    """Encode a face image (RGB) into a 128‑dimensional embedding.
    The image should contain exactly one face; otherwise the first face is used."""
    encodings = face_recognition.face_encodings(image)
    if not encodings:
        raise ValueError("Failed to encode face.")
    return encodings[0]

def compare_encodings(query_encoding: np.ndarray, stored_encodings: List[np.ndarray]) -> List[float]:
    """Compute Euclidean distances between a query encoding and a list of stored encodings.
    Returns a list of distances (lower = more similar)."""
    return [np.linalg.norm(query_encoding - enc) for enc in stored_encodings]

def similarity_score(distance: float) -> float:
    """Convert Euclidean distance to a similarity percentage (rough heuristic)."""
    # face_recognition typical threshold ~0.6 distance for matches
    # Map 0 distance -> 100% similarity, 0.6 -> 0%, linear scaling
    max_dist = 0.6
    score = max(0.0, (max_dist - distance) / max_dist) * 100
    return round(score, 2)
