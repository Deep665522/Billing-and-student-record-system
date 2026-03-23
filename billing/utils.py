def generate_bill_number():
    from .models import Bill
    last_bill = Bill.objects.all().order_by('id').last()
    if not last_bill:
        return "BILL-0001"
    last_number = int(last_bill.bill_number.split('-')[1])
    return f"BILL-{last_number + 1:04d}"

def number_to_words(n):
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",
             "Sixteen", "Seventeen", "Eighteen", "Nineteen"]

    def convert(num):
        if num < 10:
            return ones[num]
        elif num < 20:
            return teens[num - 10]
        elif num < 100:
            return tens[num // 10] + " " + ones[num % 10]
        elif num < 1000:
            return ones[num // 100] + " Hundred " + convert(num % 100)
        elif num < 100000:
            return convert(num // 1000) + " Thousand " + convert(num % 1000)
        else:
            return convert(num // 100000) + " Lakh " + convert(num % 100000)

    return convert(n).strip() + " Rupees Only"