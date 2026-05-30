class Polynomial:

    def __init__(self, coeffs: list):
        self.coeffs = list(coeffs)

    def __str__(self):

        result = []
        n = len(self.coeffs)

        for i in range(n):

            coef = self.coeffs[i]

            if coef == 0:
                continue

            power = n - i - 1

            abs_coef = abs(coef)

            if power == 0:
                term = f"{abs_coef}"

            elif power == 1:

                if abs_coef == 1:
                    term = "x"
                else:
                    term = f"{abs_coef}x"

            else:

                if abs_coef == 1:
                    term = f"x^{power}"
                else:
                    term = f"{abs_coef}x^{power}"


            if len(result) == 0:

                if coef < 0:
                    result.append("-" + term)
                else:
                    result.append(term)

        
            else:

                if coef < 0:
                    result.append(" - " + term)
                else:
                    result.append(" + " + term)
                    
        if len(result) == 0:
            return "0"

        return "".join(result)

    def __call__(self, x):

        ans = 0

        for coef in self.coeffs:
            ans = ans * x + coef

        return ans

    def __add__(self, other):

        a = self.coeffs[:]
        b = other.coeffs[:]

        while len(a) < len(b):
            a.insert(0, 0)

        while len(b) < len(a):
            b.insert(0, 0)

        c = []

        for i in range(len(a)):
            c.append(a[i] + b[i])

        return Polynomial(c)