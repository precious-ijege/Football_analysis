import cv2

def read_video(video_path):
    # Initialize a video capture object to read the video from the given path
    cap = cv2.VideoCapture(video_path)
    
    # Initialize an empty list to store the frames of the video
    frames = []
    
    # Loop to read frames from the video until no more frames are left
    while True:
        # Read a frame from the video capture object
        ret, frame = cap.read()
        
        # If ret is False, it means there are no more frames to read, so break the loop
        if not ret:
            break
        
        # Append the read frame to the frames list
        frames.append(frame)
    
    # Return the list of frames
    return frames

def save_video(output_video_frames, output_video_path):
    # Define the codec to be used for writing the video ('XVID' codec for AVI files)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    
    # Create a VideoWriter object to write the frames to a video file
    # The parameters are: output path, codec, frame rate (24 fps), frame size (width, height)
    out = cv2.VideoWriter(
        output_video_path, 
        fourcc, 
        24, 
        (output_video_frames[0].shape[1], output_video_frames[0].shape[0])
    )
    
    # Loop through each frame in the list of frames to be saved
    for frame in output_video_frames:
        # Write the frame to the video file
        out.write(frame)
    
    # Release the VideoWriter object to finalize the video file
    out.release()
