# import datetime
# now =datetime.datetime.now()

# # print(now.year)
# # print(now)

# if now.hour < 12:
#     print("현재 시간은 {}시{}분 오전입니다.".format(now.hour, now.minute))
    
# if now.hour >= 12:
#     print("현재 시간은 {}시{}분 오후입니다.".format(now.hour, now.minute))  
    
number = input("숫자입력 : ") # 사용자가 입력한 숫자가 'number'에 들어가지?
number = int(number) # 그 'number'를 정수로 바꿔주고!

    # 여기서 'num' 대신 'number'를 사용해야 해!
if number % 2 == 0 :
    print("짝수")
else :
    print("홀수")