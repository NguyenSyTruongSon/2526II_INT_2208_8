def phan_loai(credit_score, income, employment):
    if not isinstance(credit_score, int):
        return 'Invalid'
    if not isinstance(income, (int,float)):
        return 'Invalid'
    if credit_score < 300 or credit_score > 850:
        return 'Invalid'
    if income < 0 or income < 5 or income > 500:
        return 'Invalid'
    
    if 300 <= credit_score <= 500:
        risk = 'High'
    elif 501 <= credit_score <= 700:
        risk = 'Medium'
    else:
        risk = 'Low'
    if employment not in ['Contract', 'Freelance']:
        return 'Invalid'
    
    if risk == 'High':
        return 'REJECT'
    if risk == 'Medium':
        if income < 15.0:
            return 'REJECT'
        elif income >= 15.0:
            if employment == 'Contract':
                return 'APPROVE'
            elif employment == 'Freelance':
                return 'MANUAL REVIEW'
    if risk == 'Low':
        if income < 15.0:
            if employment == 'Contract':
                return 'MANUAL REVIEW'
            elif employment == 'Freelance':
                return 'REJECT'
        elif income >= 15.0:
            if employment == 'Contract':
                return 'APPROVE'
            elif employment == 'Freelance':
                return 'MANUAL REVIEW'
            
test_cases = [
    ('TC1', 299, 15.0, 'Contract', 'Invalid'),
    ('TC2', 851, 15.0, 'Freelance', 'Invalid'),
    ('TC3', 300, 14.9, 'Freelance', 'REJECT'),
    ('TC4', 500, 15.1, 'Contract', 'REJECT'),
    ('TC5', 501, 14.9, 'Freelance', 'REJECT'),
    ('TC6', 700, 14.9, 'Contract', 'REJECT'),
    ('TC7', 501, 15.0, 'Contract', 'APPROVE'),
    ('TC8', 700, 15.0, 'Freelance', 'MANUAL REVIEW'),
    ('TC9', 700, 15.1, 'Contract', 'APPROVE'),
    ('TC10', 701, 14.9, 'Freelance', 'REJECT'),
    ('TC11', 701, 14.9, 'Contract', 'MANUAL REVIEW'),
    ('TC12', 701, 15.0, 'Contract', 'APPROVE'),
    ('TC13', 701, 15.0, 'Freelance', 'MANUAL REVIEW'),
    ('TC14', 701, 15.1, 'Freelance', 'MANUAL REVIEW'),
    ('TC15', 701, 15.1, 'Contract', 'APPROVE')
]


for id_TC, credit_score, income, employment, output in test_cases:
    ket_qua = phan_loai(credit_score, income, employment)

    assert ket_qua == output, (
        f"{id_TC} Failed: "
        f"credit_score={credit_score}, income={income}, employment={employment}, "
        f"output={output}, ket_qua={ket_qua}"
    ) # thong bao loi

    print(
        f"{id_TC}: credit_score = {credit_score}, income = {income}, " 
        f"employment = {employment}, ket_qua ={ket_qua}, output ={output} -> PASSED"
        )   