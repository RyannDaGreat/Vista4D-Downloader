import rp

# We download everything here
dst_root = "./downloaded_files"

lines = rp.load_file_lines("drive_map.txt")
ids, paths = rp.list_transpose([line.split(" | ") for line in lines])
urls = ["https://drive.google.com/uc?id=" + id for id in ids]
dst_paths = rp.path_join(dst_root, paths)

rp.download_urls(
    urls,
    dst=dst_paths,
    show_progress=True,
    skip_existing=True,
    num_threads=0,  # 0 for sequential, >0 for parallel
)
