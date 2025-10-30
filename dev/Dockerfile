FROM ros:humble-ros-base

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC

# 1. Paquetes básicos de desarrollo + red + debug
RUN apt-get update && \
    apt-get install -y \
        python3-pip \
        python3-colcon-common-extensions \
        python3-rosdep \
        build-essential \
        git \
        curl \
        vim \
        iproute2 \
        iputils-ping \
        nano \
        dnsutils && \
    rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y \
    wget \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*
# 2. Inicializar rosdep (ignora error si ya estaba)
RUN rosdep init || true && \
    rosdep update

# 3. Copiar y preparar entrypoint que hace "source /opt/ros/$ROS_DISTRO"
COPY ros_entrypoint.sh /ros_entrypoint.sh
RUN chmod +x /ros_entrypoint.sh

# 4. Workspace
WORKDIR /workspace

# 5. EntryPoint y comando por defecto
ENTRYPOINT ["/ros_entrypoint.sh"]
CMD ["bash"]
