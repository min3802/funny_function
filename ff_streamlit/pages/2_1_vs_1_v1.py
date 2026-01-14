import streamlit as st

# 일단 카드 나눠주는 것 까지는 동일
# 족보가 중요

import random
# 카드는 (1~10) 2쌍
card = [n for n in range(1,11)]
cards = card+card

# 일단 카드를 두개씩 나눠주는 방법부터
random.shuffle(cards) #섞기



#카드 2장씩 나눠주기
if st.button('카드뽑기'):
    if "card_count" not in st.session_state:
        st.session_state.card_count = 0 # 카드 나눠주기 위한 카운트와 사람 생성(session_state로)
        st.session_state.a=[]
        st.session_state.b=[]
        st.session_state.a.append(cards.pop())
    elif st.session_state.card_count == 0:
        st.session_state.b.append(cards.pop())
        st.session_state.card_count += 1
    elif st.session_state.card_count == 1:
        st.session_state.a.append(cards.pop())
        st.session_state.card_count += 1
    elif st.session_state.card_count == 2:
        st.session_state.b.append(cards.pop())
        st.session_state.card_count += 1
    st.write(f'a : {st.session_state.a}')
    st.write(f'b : {st.session_state.b}')
    print(st.session_state.card_count)


# 족보 작성 (위에서부터 높은 순위)
pair = [[n,n] for n in range(1,11)] # 땡 = 같은 카드 2개 -> 같은 숫자 2개
one_two = [[1,2], [2,1]] # 알리
one_four = [[1,4], [4,1]] # 독사
nine_one = [[1,9], [9,1]] # 구삥
ten_one = [[1,10], [10,1]] # 장삥
ten_four = [[4,10], [10,4]] # 장사
four_six = [[4,6], [6,4]] # 세륙
two_eight = [[2,8], [8,2]] # 망통(끗보다도 낮음)

# 족보별로 랭크를 발급하는 함수를 생성 (else = 끗 -> 망통보다 높게)
def rank(x):
    if x in pair:
        return [10, "땡"]
    if x in one_two:
        return [9, "알리"]
    if x in one_four:
        return [8, "독사"]
    if x in nine_one:
        return [7, "구삥"]
    if x in ten_one:
        return [6, "장삥"] 
    if x in ten_four:
        return [5, "장사"]
    if x in four_six:
        return [4, "세륙"]
    if x in two_eight:
        return [1, "망통"]
    else:
        return [2, "끗"]

# 결과만 프린트 하는 함수 생성
def return_result(a,b):
    return(f'a : {a}, {rank(a)[1]}' , f'b : {b}, {rank(b)[1]}')
    


def who_is_win():
    if rank(st.session_state.a)[0]>rank(st.session_state.b)[0]:
        return("a 승리")
    if rank(st.session_state.a)[0]<rank(st.session_state.b)[0]:
        return("b 승리")
    if rank(st.session_state.a)[0]==rank(st.session_state.b)[0]:
        if rank(st.session_state.a)[0]==10: #땡인 경우
            if sum(st.session_state.a)>sum(st.session_state.b):
                return("a 승리")
            if sum(st.session_state.a)<sum(st.session_state.b):
                return("b 승리")
        if rank(st.session_state.a)[0]==2: # 끗인 경우
            if sum(st.session_state.a)%10>sum(st.session_state.b)%10:
                return("a 승리")
            if sum(st.session_state.a)%10<sum(st.session_state.b)%10:
                return("b 승리")
            if sum(st.session_state.a)%10 == sum(st.session_state.b)%10:
                return("무승부")
        else:
            return("무승부")


if st.button('결과보기'):
    st.write(who_is_win())
    st.write(return_result(st.session_state.a,st.session_state.b)[0])
    st.write(return_result(st.session_state.a,st.session_state.b)[1])

if st.button('리셋'):
    st.session_state.a=[]
    st.session_state.b=[]
    del st.session_state.card_count