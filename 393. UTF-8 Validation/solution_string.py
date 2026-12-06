class Solution:
    def validUtf8(self, data: list[int]) -> bool:
        n_bytes = 0 # num of bytes in current UTF-8 character

        for num in data:
            bin_repr = format(num, '#010b')[-8:] # get the 8 least significant bits

            # process new UTF-8 char
            if n_bytes == 0:
                # get number of 1's in the beginning of the string
                for bit in bin_repr:
                    if bit == '0':
                        break
                    n_bytes += 1
                
                # 1 byte chars
                if n_bytes == 0:
                    continue
                
                # needs to be between 1 to 4 bytes, with no 0 start for a 1-byte character - invalid cases
                if n_bytes == 1 or n_bytes > 4:
                    return False
            else:
                # see if the '10xxxxxx' pattern holds
                if not (bin_repr[0] == '1' and bin_repr[1] == '0'):
                    return False
            
            n_bytes -= 1 # reduce bytes after each processing iteration
        
        return n_bytes == 0 # edge case where incomplete data exists
