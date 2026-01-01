import cv2 import boto3 import openai from concurrent.futures import ThreadPoolExecutor

async def process_video_task(s3_key: str, user_id: str): # 1. Download from S3 EU region video_path = download_from_s3(s3_key)

# 2. Frame Extraction & Optimization
frames = extract_optimized_frames(video_path, count=10)

# 3. Parallel AI Inference
with ThreadPoolExecutor() as executor:
    results = list(executor.map(call_openai_vision, frames))

# 4. Store in Supabase/Postgres
save_results_to_db(user_id, results)


def extract_optimized_frames(path, count=10): cap = cv2.VideoCapture(path) total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) step = total_frames // count frames = []

for i in range(count):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i * step)
    ret, frame = cap.read()
    if ret:
        # Resize for OpenAI optimization
        resized = cv2.resize(frame, (512, 512))
        frames.append(resized)
cap.release()
return frames


def call_openai_vision(frame): # Logic to convert frame to base64 and call gpt-4-vision-preview return "Athlete posture: Optimized"