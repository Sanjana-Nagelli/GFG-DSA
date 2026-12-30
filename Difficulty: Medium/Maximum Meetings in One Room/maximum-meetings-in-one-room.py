class Solution:
    def maxMeetings(self, s, f):
        # code here
        meetings = []

        for i in range(len(s)):
            meetings.append((f[i], s[i], i + 1))

        meetings.sort(key=lambda x: (x[0], x[2]))

        count = []
        last_end = -1

        for end, start, pos in meetings:
            if last_end < start:
                count.append(pos)
                last_end = end
                

        return sorted(count)
