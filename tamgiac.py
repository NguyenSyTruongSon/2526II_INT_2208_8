def phan_loai(a,b,c):
    if a>100 or a<1:
        return 'Invalid'
    if b>100 or b<1:
        return 'Invalid'
    if c>100 or c<1:
        return 'Invalid'
    
    if a+b<=c or a+c<=b or b+c<=a:
        return 'Not a Triangle'
    else:
        if a==b and b==c and a==c:
            return 'Equilateral'
        elif a==b or b==c or a==c:
            return 'Isosceles'
        else:
            return 'Scalene'

test_cases = [
    # A: Invalid input
    ('TC1',0, 50, 50, 'Invalid'),
    ('TC2',101, 50, 50, 'Invalid'),    
    # B : Invalid input     
    ('TC3',50, 0, 50, 'Invalid'),
    ('TC4',50, 101, 50, 'Invalid'),
    # C: Invalid input
    ('TC5',50, 50, 0, 'Invalid'),
    ('TC6',50, 50, 101, 'Invalid'),
    # Logic nghiep vu:
    ('TC7',10, 20, 50, 'Not a Triangle'),
    ('TC8',1, 2, 3, 'Not a Triangle'),
    ('TC9',50, 50, 50, 'Equilateral'),
    ('TC10',100, 100, 100, 'Equilateral'),
    ('TC11',50, 50, 40, 'Isosceles'),
    ('TC12',40, 50, 50, 'Isosceles'),
    ('TC13',50, 40, 50, 'Isosceles'),
    ('TC14',3, 4, 5, 'Scalene'),
    ('TC15',98, 99, 100, 'Scalene'),
]



for id_tc, a, b, c, output in test_cases:
    kq = phan_loai(a,b,c)

    assert kq == output, (
        f"{id_tc} Failed: "
        f"a={a}, b={b}, c={c}"
        f"output={output}, kq={kq}"
    )   # thong bao loi

    print(
        f"{id_tc}: a={a}, b={b}, c={c} "
        f"kq={kq}, output={output} -> PASSED"
    )