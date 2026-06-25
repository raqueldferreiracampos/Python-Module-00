def ft_count(day, max):
    if (day > max):
        print("Harvest time!")
        return
    print("Day", day)
    ft_count(day + 1, max)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    ft_count(1, days)
