docker run -it --name ros2-dev \
    -v $(pwd)/planner:/workspace/planner \
    -v $(pwd)/robot:/workspace/robot \
    ros2-dev:humble
    