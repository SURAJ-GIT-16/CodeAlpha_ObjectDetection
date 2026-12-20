
"""
CODEALPHA INTERNSHIP - TASK 4
OBJECT DETECTION AND TRACKING
Using YOLOv8, OpenCV and ByteTrack
"""

from pathlib import Path
from datetime import datetime

import cv2
from ultralytics import YOLO


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

MODEL_NAME = "yolov8n.pt"
CONFIDENCE = 0.25
TRACKER = "bytetrack.yaml"

# Create required folders automatically
INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)


# ==========================================
# 2. GET INPUT FILE
# ==========================================

def get_file_path():

    print("\nEnter the file path.")
    print("Example: input/test.jpg")
    
    user_path = input("File path: ").strip().strip('"')

    file_path = Path(user_path).expanduser()

    if not file_path.is_absolute():
        file_path = BASE_DIR / file_path

    file_path = file_path.resolve()

    if not file_path.is_file():
        print("\nERROR: File not found!")
        return None

    return file_path


# ==========================================
# 3. IMAGE OBJECT DETECTION
# ==========================================

def detect_image(model):

    print("\n--- IMAGE OBJECT DETECTION ---")

    image_path = get_file_path()

    if image_path is None:
        return

    try:
        # Perform object detection
        results = model.predict(
            source=str(image_path),
            conf=CONFIDENCE,
            verbose=False
        )

        result = results[0]

        # Draw bounding boxes and labels
        annotated_image = result.plot()

        # Create output folder
        save_folder = OUTPUT_DIR / "image_detection"
        save_folder.mkdir(parents=True, exist_ok=True)

        # Save detected image
        save_path = save_folder / f"{image_path.stem}_detected.jpg"

        success = cv2.imwrite(
            str(save_path),
            annotated_image
        )

        if not success:
            print("Could not save the output image.")
            return

        print("\nImage detection completed successfully!")

        # Display detected objects
        if result.boxes is not None:
            print("\nDetected objects:")

            for box in result.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                object_name = model.names[class_id]

                print(
                    f"{object_name}: "
                    f"{confidence * 100:.2f}% confidence"
                )

        print(f"\nSaved image: {save_path}")

        # Display output image
        cv2.imshow("YOLO Object Detection", annotated_image)
        print("\nPress any key to close the image window.")
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    except Exception as error:
        print(f"\nImage detection error: {error}")


# ==========================================
# 4. VIDEO AND WEBCAM TRACKING
# ==========================================

def run_tracking(model, source, save_path, window_title):

    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("\nERROR: Could not open video or webcam.")
        return

    # Get video properties
    fps = cap.get(cv2.CAP_PROP_FPS)

    if fps <= 0 or fps > 120:
        fps = 30.0

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if width <= 0 or height <= 0:
        print("ERROR: Invalid video dimensions.")
        cap.release()
        return

    # Create output video writer
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        str(save_path),
        fourcc,
        fps,
        (width, height)
    )

    if not writer.isOpened():
        print("ERROR: Could not create output video.")
        cap.release()
        return

    frame_count = 0

    print("\nTracking started!")
    print("Press Q in the video window to stop.")

    try:

        while True:

            # Read one frame at a time
            ret, frame = cap.read()

            if not ret:
                break

            # Detect and track objects
            results = model.track(
                source=frame,
                conf=CONFIDENCE,
                tracker=TRACKER,
                persist=True,
                verbose=False
            )

            # Draw bounding boxes and tracking IDs
            annotated_frame = results[0].plot()

            # Save processed frame
            writer.write(annotated_frame)

            # Display processed frame
            cv2.imshow(
                window_title,
                annotated_frame
            )

            frame_count += 1

            # Press Q or ESC to stop tracking
            key = cv2.waitKey(1) & 0xFF

            if key == ord("q") or key == 27:
                print("\nTracking stopped by user.")
                break

    except KeyboardInterrupt:
        print("\nTracking interrupted by user.")

    finally:

        # Release resources
        cap.release()
        writer.release()
        cv2.destroyAllWindows()

    if frame_count > 0:

        print("\nTracking completed successfully!")

        print(f"Total processed frames: {frame_count}")

        print(f"Video saved at: {save_path}")

    else:
        print("\nNo video frames were processed.")


# ==========================================
# 5. VIDEO OBJECT TRACKING
# ==========================================

def track_video(model):

    print("\n--- VIDEO OBJECT TRACKING ---")

    video_path = get_file_path()

    if video_path is None:
        return

    save_folder = OUTPUT_DIR / "video_tracking"
    save_folder.mkdir(parents=True, exist_ok=True)

    save_path = save_folder / f"{video_path.stem}_tracked.mp4"

    run_tracking(
        model=model,
        source=str(video_path),
        save_path=save_path,
        window_title="YOLO Video Object Tracking"
    )


# ==========================================
# 6. REAL-TIME WEBCAM TRACKING
# ==========================================

def track_webcam(model):

    print("\n--- REAL-TIME WEBCAM TRACKING ---")

    print("Webcam will start shortly.")
    print("Press Q in the webcam window to stop.")

    save_folder = OUTPUT_DIR / "webcam_tracking"
    save_folder.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    save_path = save_folder / f"webcam_{timestamp}.mp4"

    run_tracking(
        model=model,
        source=0,
        save_path=save_path,
        window_title="YOLO Real-Time Object Tracking"
    )


# ==========================================
# 7. MAIN APPLICATION
# ==========================================

def main():

    print("=" * 50)
    print("       YOLO OBJECT DETECTION")
    print("          AND TRACKING")
    print("      CodeAlpha Internship Task 4")
    print("=" * 50)

    # Load YOLO model once
    try:

        print("\nLoading YOLO model...")

        model = YOLO(MODEL_NAME)

        print("YOLO model loaded successfully!")

    except Exception as error:

        print(f"\nCould not load YOLO model: {error}")
        return

    # Application menu
    while True:

        print("\n" + "=" * 40)
        print("             MAIN MENU")
        print("=" * 40)

        print("1. Detect objects in an image")
        print("2. Track objects in a video")
        print("3. Real-time tracking using webcam")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":

            detect_image(model)

        elif choice == "2":

            track_video(model)

        elif choice == "3":

            track_webcam(model)

        elif choice == "4":

            print("\nThank you for using the application!")
            print("CodeAlpha Internship - Task 4")
            break

        else:

            print("\nInvalid choice! Please enter 1, 2, 3 or 4.")


# ==========================================
# 8. PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nApplication closed by user.")

    finally:
        cv2.destroyAllWindows()
