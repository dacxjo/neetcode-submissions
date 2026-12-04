class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        result = set()
        for email in emails:
            local, domain = email.split("@")

            if '.' in local:
                local = local.replace(".","")
            
            if '+' in local:
                local_temp, *resto = local.split('+')

                local = local_temp
            
            final = local + '@' +domain
            result.add(final)
        
        return len(result)
