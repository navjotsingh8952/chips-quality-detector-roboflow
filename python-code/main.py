import cv2
from PIL import Image
from inference_sdk import InferenceHTTPClient


def main():
    cap = cv2.VideoCapture(url)  # 0 is the default camera
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        exit()

    # Set the desired display size
    display_width = 960  # Width to display
    display_height = 540  # Height to display
    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()

        if not ret:
            print("Failed to grab frame.")
            break

        # Perform inference on the frame
        result = {}

        # Convert the frame to a PIL image
        image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        # result = CLIENT.infer(image, model_id="capstone-chips-detection/7")

        # Print the result (or you can visualize the result as needed)
        print(result)

        # Parse the result to get predictions
        predictions = result.get('predictions', [])

        # Draw bounding boxes and labels
        for prediction in predictions:
            x_center = prediction['x']
            y_center = prediction['y']
            box_width = prediction['width']
            box_height = prediction['height']
            class_label = prediction['class']
            confidence = prediction['confidence']

            # Calculate the top-left and bottom-right coordinates of the bounding box
            x1 = int(x_center - box_width / 2)
            y1 = int(y_center - box_height / 2)
            x2 = int(x_center + box_width / 2)
            y2 = int(y_center + box_height / 2)

            # Draw the bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Add the label with confidence
            label = f'{class_label}: {confidence:.2f}'
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
        resized_frame = cv2.resize(frame, (display_width, display_height))
        # Display the frame
        cv2.imshow('Webcam Feed', resized_frame)

        # Press 'q' to quit the webcam feed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the capture and close any OpenCV windows
    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    # Initialize inference client
    CLIENT = InferenceHTTPClient(
        api_url="https://detect.roboflow.com",
        api_key="jI1t6BoedXihwe5TcuVw"
    )

    # Open a connection to the webcam
    url = "http://192.168.29.88:8080/video"
    main()
