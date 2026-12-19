class Solution:
    def capitalizeTitle(self, title: str) -> str:
        words = title.split()
        ans = []

        for i in range(len(words)):
            result = ""

            if len(words[i]) <= 2:
                result = words[i].lower()

            else:
                for j in range(len(words[i])):
                    if j == 0:
                        result += words[i][j].upper()
                    else:
                        result += words[i][j].lower()

            ans.append(result)

        return " ".join(ans)