import streamlit as st
import random

def lotte(my_input):
    number = [] 

    if my_input.strip() == "":
        number = random.sample(range(1, 46), 6)
        number.sort()
        return f"랜덤 번호 생성: {number}"

    parts = my_input.split(',')
        
    for p in parts:
        p = p.strip()

        num = int(p)

        if num < 1 or num > 45:
            return "1~45 사이 숫자만 입력하세요."
            
        if num in number:
            return "중복된 숫자가 있습니다."
            
        number.append(num)

    if len(number) > 0:
        while len(number) < 6:
            num = random.randint(1, 45)
            if num not in number:
                number.append(num)

    number.sort()
    return f"완성된 번호: {number}"


st.title("마이 페이지")

my_input = st.text_input('1~45까지 숫자를 입력하세요 (예: 1,22,33) : ')

if st.button("번호 생성하기"):
    result = lotte(my_input)
    st.text(result)
