#String encoding n_string|length1;length2;length3|

class Solution:

    def encode(self, strs: List[str]) -> str:
        header = str(len(strs)) + "|"
        payload = ""
        for string in strs:
            header += str(len(string)) + ";"
            payload += string

        header = header[:-1] + "|"
        return header + payload

    def decode(self, s: str) -> List[str]:
        print(s)
        end_n_string = s.find("|")
        n_string = int(s[0:end_n_string])

        if n_string == 0:
            return []
        end_list_lengths = s.find("|",end_n_string+1)
        lengths = [int(string) for string in s[end_n_string+1:end_list_lengths].split(";")]

        payload = s[end_list_lengths+1:]

        result = []
        acc = 0
        for length in lengths:
            result.append(payload[acc:acc+length])
            acc += length
        return result