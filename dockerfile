# Sử dụng image Jenkins gốc làm nền
FROM jenkins/jenkins:lts

# Chuyển sang quyền root để cài đặt phần mềm
USER root

# Cập nhật và cài đặt Python3, Pip và sshpass
RUN apt-get update && \
    apt-get install -y python3 python3-pip sshpass && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Trả lại quyền cho user jenkins (tùy chọn, nhưng nếu bạn dùng user: root trong compose thì có thể bỏ qua)
USER root