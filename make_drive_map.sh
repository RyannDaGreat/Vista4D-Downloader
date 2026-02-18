# I learned this command from https://gemini.google.com/share/98fe5ff291f8
# Apparently rclone can use google drive lol? There are instructions in that chat on how to link to your account
# Use this to create drive_map.txt
rclone lsf -R gdrive:JordanAWSDownloads --format "ip" --files-only --separator " | " | tee drive_map.txt
