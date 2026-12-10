from dateutil.parser import parse
from dateutil.relativedelta import relativedelta


def date_diff(start, end):
    diff = relativedelta(parse(end), parse(start))
    return f"{diff.years} р., {diff.months} міс., {diff.days} дн."
