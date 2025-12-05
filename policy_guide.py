import sys
import json
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# 환경 변수 로드
load_dotenv()

def main():
    try:
        # Node.js에서 전달받은 JSON 데이터 읽기
        if len(sys.argv) < 2:
            print(json.dumps({"error": "No input data"}))
            return

        input_data = json.loads(sys.argv[1])
        
        # 데이터 추출
        method = input_data.get("method", "")
        docs = input_data.get("docs", "")
        desc = input_data.get("desc", "")

        # LLM 설정
        llm = ChatOpenAI(
            model="gpt-4o",
            temperature=0.5,
            max_tokens=1000,
            openai_api_key=os.environ.get("OPENAI_API_KEY")
        )

        # 프롬프트 작성
        system_prompt = (
            "당신은 청년 정책 전문가입니다. "
            "주어진 정책 정보를 바탕으로 사용자가 이해하기 쉬운 '신청 가이드'를 JSON 형식으로 작성해주세요. "
            "반드시 아래 JSON 구조만 출력해야 합니다.\n"
            "{\n"
            "  \"summary\": \"정책 한줄 요약 (50자 이내)\",\n"
            "  \"steps\": [\"신청 단계1\", \"신청 단계2\", ...],\n"
            "  \"required_docs\": [\"필요서류1\", \"필요서류2\", ...],\n"
            "  \"tips\": \"신청 시 유의할 점이나 꿀팁 한 문장\"\n"
            "}"
        )

        user_prompt = (
            f"신청방법: {method}\n"
            f"제출서류: {docs}\n"
            f"지원내용: {desc}\n\n"
            "위 내용을 바탕으로 가이드를 작성해주세요."
        )

        # LLM 호출
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]
        
        response = llm.invoke(messages)
        
        # 결과 출력 (Node.js가 가져갈 데이터)
        # 마크다운 코드블록(```json ... ```) 제거 후 순수 JSON만 출력
        content = response.content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1]
            if content.endswith("```"):
                content = content.rsplit("\n", 1)[0]
        
        print(content)

    except Exception as e:
        # 에러 발생 시 빈 JSON 객체 반환 (서버 죽지 않게)
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    main()
