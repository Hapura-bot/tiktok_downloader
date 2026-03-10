import streamlit as st
import yt_dlp
import os

st.set_page_config(page_title="Trình Tải Video TikTok/Douyin", page_icon="🎥", layout="centered")

st.markdown("""
<div style='text-align: center'>
    <h1 style='color: #ff0050'>🎥 TikTok/Douyin Downloader</h1>
    <p style='color: #aaa'>Tải video yêu thích của bạn không bị dính logo (watermark) từ TikTok và Douyin</p>
</div>
""", unsafe_allow_html=True)

st.write("---")

url = st.text_input("Nhập liên kết (URL) video TikTok hoặc Douyin:", placeholder="Ví dụ: https://www.tiktok.com/@user/video/123456789")

if st.button("Tải Video", type="primary", use_container_width=True):
    if not url.strip():
        st.warning("⚠️ Vui lòng nhập đường dẫn video hợp lệ.")
    else:
        try:
            with st.spinner("⏳ Đang lấy thông tin và tải video... Vui lòng đợi trong giây lát."):
                # Cấu hình yt-dlp để tải video
                ydl_opts = {
                    'outtmpl': '%(id)s.%(ext)s',
                    'format': 'best',
                    'quiet': True,
                    'no_warnings': True
                }
                
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info_dict = ydl.extract_info(url, download=True)
                    video_id = info_dict.get("id", "video")
                    ext = info_dict.get("ext", "mp4")
                    filename = f"{video_id}.{ext}"
                    title = info_dict.get("title", "video_tiktok_douyin")
            
            if os.path.exists(filename):
                st.success(f"✅ Đã tải xong video!")
                
                with open(filename, "rb") as file:
                    video_bytes = file.read()
                    
                    st.video(video_bytes)
                    
                    st.download_button(
                        label="💾 Lưu Video Này Về Máy",
                        data=video_bytes,
                        file_name=f"{title}.{ext}",
                        mime="video/mp4",
                        use_container_width=True
                    )
                
                # Cleanup the downloaded file after loading it to memory to save space
                try:
                    os.remove(filename)
                except:
                    pass
            else:
                st.error("❌ Đã xảy ra lỗi: Không thể tìm thấy file sau khi tải xuống.")
                
        except Exception as e:
            st.error(f"❌ Đã xảy ra lỗi khi tải video. Vui lòng kiểm tra lại link!\nChi tiết: `{str(e)}`")
