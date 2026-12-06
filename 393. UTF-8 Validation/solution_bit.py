class Solution:
    def validUtf8(self, data: list[int]) -> bool:
        n_bytes = 0 # num of bytes in current UTF-8 character
        
        # mask1 checks if most significant bit is set or not
        # mask2 checks if 2nd most significant bit is set or not
        mask1, mask2 = 1 << 7, 1 << 6

        for num in data:
            mask = 1 << 7 # get number of set MSB in the byte if this is start of UTF-8 char

            if n_bytes == 0:
                while mask & num:
                    n_bytes += 1
                    mask = mask >> 1
                
                # 1-byte chars
                if n_bytes == 0:
                    continue
                
                # invalid cases
                if n_bytes == 1 or n_bytes > 4:
                    return False
            else:
                # check if '10' pattern for most and 2nd most significant bits are set
                if not (num & mask1 and not (num & mask2)):
                    return False
            
            n_bytes -= 1
        
        return n_bytes == 0 # edge case where incomplete data exists
