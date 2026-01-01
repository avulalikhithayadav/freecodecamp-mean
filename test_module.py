from mean_var_std import calculate

def test_calculate():
    result = calculate([0,1,2,3,4,5,6,7,8])
    assert result['sum'][2] == 36
    assert result['max'][2] == 8
    assert result['min'][2] == 0

test_calculate()
print("Tests passed")
