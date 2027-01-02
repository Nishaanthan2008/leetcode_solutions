class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        key_index={"type":0,"color":1,"name":2}
        idx = key_index[ruleKey]
        c=0
        for i in items:
            if i[idx]==ruleValue:
                c+=1
        return c

        