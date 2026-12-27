
import cv2
import os
from deepface import DeepFace


def run_face_verification(reference_img_path):

    # Check whether the reference photo exists
    if not os.path.exists(reference_img_path):
        print(f"Error: Reference image not found: {reference_img_path}")
        return

    # Open webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Unable to open webcam.")
        return

    frame_check_rate = 5
    frame_count = 0

    status_text = "Waiting for face..."
    status_color = (0, 165, 255)

    print("Face Verification System Started!")
    print("Press ESC to exit.")

    try:
        while cap.isOpened():

            success, frame = cap.read()

            if not success:
                print("Error: Unable to read webcam frame.")
                break

            # Mirror the webcam view
            frame = cv2.flip(frame, 1)

            frame_count += 1

            # Compare faces every 5 frames
            if frame_count % frame_check_rate == 0:

                try:
                    result = DeepFace.verify(
                        img1_path=frame,
                        img2_path=reference_img_path,
                        model_name="VGG-Face",
                        detector_backend="opencv",
                        enforce_detection=True
                    )

                    if result["verified"]:
                        status_text = "ACCESS GRANTED: Identity Verified!"
                        status_color = (0, 255, 0)

                    else:
                        status_text = "ACCESS DENIED: Match Failed"
                        status_color = (0, 0, 255)

                except Exception as e:
                    status_text = "Face not detected / Verification error"
                    status_color = (0, 165, 255)
                    print("Verification message:", str(e))

            # Display status
            cv2.putText(
                frame,
                status_text,
                (20, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                status_color,
                2
            )

            cv2.imshow(
                "Biometric Face Verification System",
                frame
            )

            # Exit using ESC
            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("Face Verification System Closed.")


if __name__ == "__main__":

    run_face_verification("my_profile.jpg")