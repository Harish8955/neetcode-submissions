class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        result = [0] * len(temperatures)
        st = []  

        for i, temp in enumerate(temperatures):
            while st and temp > temperatures[st[-1]]:
                prev_idx = st.pop()
                result[prev_idx] = i - prev_idx
            st.append(i)

        return result