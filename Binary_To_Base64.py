import base64

# 1. 원본 이미지 읽기
with open("base64png.png", "rb") as f:
    binary_data = f.read()  # 이게 진짜 진짜 순수 바이너리 데이터입니다!

# 2. [선택] 0과 1의 텍스트 형태로 저장하고 싶다면?
binary_string = " ".join(f"{byte:08b}" for byte in binary_data)
with open("result_binary.txt", "w", encoding="utf-8") as f:
    f.write(binary_string)
print("1단계: 0과 1로 이루어진 result_binary.txt 생성 완료!")

# 3. [핵심] 진짜 바이너리 데이터(binary_data)를 바로 Base64로 변환하기
encoded_string = base64.b64encode(binary_data) # 변수명을 주의하세요!
base64_text = encoded_string.decode('utf-8')

with open("result_base64.txt", "w", encoding="utf-8") as f:
    f.write(base64_text)
print("2단계: 진짜 Base64로 이루어진 result_base64.txt 생성 완료!")