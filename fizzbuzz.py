def fb(n: int) -> str:
    """
    FizzBuzz 判定を行う関数。
    3 で割り切れる場合は 'Fizz'、
    5 で割り切れる場合は 'Buzz'、
    両方で割り切れる場合は 'FizzBuzz'、
    いずれでもない場合は数値を文字列で返す。

    Parameters
    ----------
    n : int
        判定対象の整数

    Returns
    -------
    str
        FizzBuzz 判定結果
    """
    if not isinstance(n, int):
        raise TypeError("fb() の引数 n は int 型である必要があります。")

    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


if __name__ == "__main__":
    i = 1
    while i <= 20:
        print(i, fb(i))
        i += 1
