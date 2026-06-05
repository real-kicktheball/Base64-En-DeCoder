import base64

# 1. Base64로 인코딩된 텍스트 파일 읽기
try:
    with open("result_base64.txt", "r", encoding="utf-8") as f:
        base64_text = f.read()

    # 2. Base64 텍스트를 원래의 바이너리 데이터로 디코딩
    # (글자 형태를 다시 컴퓨터가 이해하는 이진 데이터로 바꿉니다)
    decoded_binary = base64.b64decode(base64_text)

    # 3. 바이너리 데이터를 이미지 파일(.png)로 저장하기
    output_image_path = "restored_image.png"
    with open(output_image_path, "wb") as image_file:
        image_file.write(decoded_binary)

    print(f"🎉 복원 완료! '{output_image_path}' 파일이 생성되었습니다.")

except FileNotFoundError:
    print("❌ 에러: 'result_base64.txt' 파일을 찾을 수 없습니다. 먼저 인코딩을 진행해주세요.")