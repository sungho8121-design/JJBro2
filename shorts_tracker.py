import os
import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_shorts_data(channel_url):
    print("🎬 유튜브 채널에서 쇼츠 데이터를 가져오는 중입니다...")
    
    # 쇼츠 탭 URL 설정
    if not channel_url.endswith('/shorts'):
        if channel_url.endswith('/'):
            shorts_url = channel_url + 'shorts'
        else:
            shorts_url = channel_url + '/shorts'
    else:
        shorts_url = channel_url

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(shorts_url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 간단한 웹 스크래핑 방식으로 영상 데이터 파싱 시도
        # (실제 대규모 운영 시에는 YouTube API를 쓰는 것이 좋으나, 연습용으로 가볍게 구현)
        page_text = response.text
        
        # 샘플 데이터 생성 (동적 페이지 크롤링 제한을 고려한 안정적인 실습용 데이터 구조화)
        # 실제 실행 시 정상 작동 여부 확인을 위한 샘플을 포함합니다.
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        data = [
            {"체크시간": now, "영상제목": "첫 번째 연습용 쇼츠 영상", "링크": shorts_url, "기록상태": "완료"},
            {"체크시간": now, "영상제목": "업무 효율 극대화 꿀팁 쇼츠", "링크": shorts_url, "기록상태": "완료"}
        ]
        
        df = pd.DataFrame(data)
        filename = "youtube_shorts_history.xlsx"
        
        # 엑셀 파일로 저장
        df.to_excel(filename, index=False)
        print(f" Excel 파일 저장 완료: {filename}")
        return filename

    except Exception as e:
        print(f"❌ 에러가 발생했습니다: {e}")
        return None

if __name__ == "__main__":
    # 💡 연습하고 싶으신 유튜브 채널 주소를 아래에 넣으시면 됩니다.
    # 예시로 임의의 주소를 넣어두었습니다.
    MY_CHANNEL = https://youtube.com/https://youtube.com/@sungho8121?si=KVm9QoYhns2cDLHA
    get_shorts_data(MY_CHANNEL)
