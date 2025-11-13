import datetime
import json
import urllib.parse
import urllib.request

def get_kma_mid_term_forecast_api():
  service_key = 'ymoHff2O+GPqWZ9psSt2T2+oloa34elsshwdTp4esIJzGE8S8FsAIkVsK+0F7D7LG0lJ+cH784/fl5mfKxoWMg=='
  stn_id = '109' #서울 , #108 : 전국 (언제 바뀔지는 모름)

  now = datetime.datetime.now()
  tm_fc = now.strftime('%Y%m%d') + ('0600' if now.hour < 18 else '1800')
  # 현재 시간이 18시 이전이면 오늘 오전 6시 발표를 사용
  # 그 이후이면 오늘 오후 6시 발표를 사용

  url = "https://apis.data.go.kr/1360000/MidFcstInfoService/getMidFcst"

  other_params = {
    'pagNo' : '1',
    'numOfRows': 10,
    'dataType' : 'JSON',
    'stnId': stn_id,
    'tmFc': tm_fc
  }
  # 소포를 보내는 경우 - 주소 - & # - 금지된 기호를 사용할 수 없다 (우체국 입장)
  # %20 - 한 칸 띄어쓰기(공백)
  # + - %20
  encoded_key = urllib.parse.quote_plus(service_key)
  other_query_string = urllib.parse.urlencode(other_params)
  request_url = f"{url}?serviceKey={encoded_key}&{other_query_string}"

  print(f"API 요청 URL: {request_url}\n")

# request : 작업이다
# response : 작업을 시작한다

  response = urllib.request.urlopen(request_url)
  response_body = response.read().decode('utf-8')

  data = json.loads(response_body)

  if data['response']['header']['resultCode'] == '00':
    items = data['response']['body']['items']['item']
    forecast_item = items[0] if items else None
    #예보 데이터가 성종적으로 추출되었다면 출력
    if forecast_item:
      print(f"---서울 지역 중기 예보 ({tm_fc[:8]} 발표) ---")
      print(f"발표시각: {tm_fc[:4]}년 {tm_fc[4:6]}월 {tm_fc[6:8]}일 {tm_fc[8:10]}시")
      print(f"\n중기 기상전망: {forecast_item['wfSv']}")
    else:
      print("날씨 예보 정보를 찾을 수 없습니다. (데이터가 비어있을 수 있습니다.)")
  else:
    print(f"API 요청 실패: {data['response']['header']['resultCode']} - {data['response']['header']['resultMsg']}")

# 함수 실행
get_kma_mid_term_forecast_api()














