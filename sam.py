import datetime
import json
import urllib.parse
import urllib.request


def get_kma_mid_term_forecast_api():
  service_key = 'SnIAmjknjSIk0caKte4SIAguIlxKcdcJSJ/cW/rIlSeUj9R8CRrWn/yDO73sji+kUREFuWz62MfP5ZkwC+9RdA=='  # 일반 인증키(Decoding)
  stn_id = '109'  # 서울 관측소 ID

  now = datetime.datetime.now()
  tm_fc = now.strftime('%Y%m%d') + ('0600' if now.hour < 18 else '1800')

  url = "http://apis.data.go.kr/1360000/MidFcstInfoService/getMidFcst"
  other_params = {
    'pageNo': '1',
    'numOfRows': '10',
    'dataType': 'JSON',
    'stnId': stn_id,
    'tmFc': tm_fc
  }

  encoded_key = urllib.parse.quote_plus(service_key)
  other_query_string = urllib.parse.urlencode(other_params)
  request_url = f"{url}?serviceKey={encoded_key}&{other_query_string}"

  print(f"API 요청 URL: {request_url}\n")

  response = urllib.request.urlopen(request_url)
  response_body = response.read().decode('utf-8')

  # JSON 형식으로 변환하여 data 변수에 할당
  data = json.loads(response_body)  # JSON 형식으로 변환

  # API 응답 전체 출력 (디버깅 용도)
  # print(json.dumps(data, indent=4, ensure_ascii=False))

  if data['response']['header']['resultCode'] == '00':
    items = data['response']['body']['items']['item']
    forecast_item = items[0] if items else None

    if forecast_item:
      print(f"--- 서울 지역 중기 예보 ({tm_fc[:8]} 발표) ---")
      print(f"발표시각: {tm_fc[:4]}년 {tm_fc[4:6]}월 {tm_fc[6:8]}일 {tm_fc[8:10]}시")
      print(f"\n중기 기상전망: {forecast_item['wfSv']}")
    else:
      print("날씨 예보 정보를 찾을 수 없습니다.")
  else:
    print(f"API 요청 실패: {data['response']['header']['resultCode']} - {data['response']['header']['resultMsg']}")


# 함수 실행
get_kma_mid_term_forecast_api()





