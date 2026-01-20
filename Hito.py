def Human_Input(Hand_List) -> None:
    Action_Type : str = ''
    Status : str = 'What_Action'
    while True:
        if Status == 'What_Action':
            Action_Type = input('何をしますか')
            if Action_Type.lower() in ('たたく', '叩く', 'こうげき', '攻撃', 'kougeki', 'attack', 'tataku', 'punch'):
                Action_Type = 'Punch'
                Status = 'What_Action_My_Hand'
                continue
            
            elif Action_Type.lower() in ('ぶんれつ', '分裂', 'bunretu', 'bunretsu', 'bunnretu', 'bunnretsu', 'split'):
                if (Hand_List[0] == 0 and Hand_List[1] != 0 and Hand_List[1] % 2 == 0) or (Hand_List[1] == 0 and Hand_List[0] != 0 and Hand_List[0] % 2 == 0):
                    Action_Type = 'Split'
                    Status = 'What_Action_My_Hand'
                else:
                    print('有効な行動を選択してください')
                    continue
            else:
                print('有効な文章を入力してください')
                continue
        
        elif Status == 'What_Action_My_Hand':
            if Action_Type == 'Punch':
                Punch_My_Hand : str = ''
                while True:
                    Punch_My_Hand = input('どっちの手でたたきますか')
                    if Punch_My_Hand.lower() in ('みぎ', 'みぎて', '右', '右手', 'migi', 'migite', 'right', 'right_hand'):
                        if Hand_List[0] == 0:
                            print('有効な手を選択してください')
                            continue
                        Punch_My_Hand = 'Right_Hand'
                        Status = 'What_Punch_Opponent_Hand'
                        break
                    elif Punch_My_Hand.lower() in ('ひだり', 'ひだりて', '左', '左手', 'hidari', 'hidarite', 'left', 'left_hand'):
                        if Hand_List[1] == 0:
                            print('有効な手を選択してください')
                            continue
                        Punch_My_Hand = 'Left_Hand'
                        Status = 'What_Punch_Opponent_Hand'
                        break
                    elif Punch_My_Hand.lower() in ('キャンセル', 'kyanseru', 'kyannseru', 'cansel'):
                        Status = 'What_Action'
                        Action_Type : str = ''
                        continue
                    else:
                        print('有効な文章を入力してください')
                        continue
                    
            elif Action_Type == 'Split':
                Split_My_Hand : str = ''
                while True:
                    Split_My_Hand = input('どっちの手でぶんれつしますか')
                    if Split_My_Hand.lower() in ('みぎ', 'みぎて', '右', '右手', 'migi', 'migite', 'right', 'right_hand'):
                        Split_My_Hand = 'Right_Hand'
                        return [Split_My_Hand[0], 'S']
                    elif Split_My_Hand.lower() in ('ひだり', 'ひだりて', '左', '左手', 'hidari', 'hidarite', 'left', 'left_hand'):
                        Split_My_Hand = 'Left_Hand'
                        return [Split_My_Hand[0], 'S']
                    elif Split_My_Hand.lower() in ('キャンセル', 'cansel'):
                        Status = 'What_Action'
                        Action_Type : str = ''
        elif Status == 'What_Punch_Opponent_Hand':
            Punch_Opponent_Hand : str = ''
            while True:
                Punch_Opponent_Hand = input('どっちの手をたたきますか')
                if Punch_Opponent_Hand.lower() in ('みぎ', 'みぎて', '右', '右手', 'migi', 'migite', 'right', 'right_hand'):
                    if Hand_List[2] == 0:
                        print('有効な手を選択してください')
                        continue
                    Punch_Opponent_Hand = 'Right_Hand'
                    return [Punch_My_Hand, Punch_Opponent_Hand]
                elif Punch_Opponent_Hand.lower() in ('ひだり', 'ひだりて', '左', '左手', 'hidari', 'hidarite', 'left', 'left_hand'):
                    if Hand_List[3] == 0:
                        print('有効な手を選択してください')
                        continue
                    Punch_Opponent_Hand = 'Left_Hand'
                    return [Punch_My_Hand, Punch_Opponent_Hand]
                elif Punch_Opponent_Hand.lower() in ('キャンセル', 'cansel'):
                    Status = 'What_Action_My_Hand'
                    continue
                else:
                    print('有効な文章を入力してください')
                    continue
print(Human_Input([1, 1, 1, 1]))