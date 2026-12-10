class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        val_weight_dict = { k: v for k, v in items1 }

        for k, v in items2:
            if k in val_weight_dict:
                val_weight_dict[k] += v
            else:
                val_weight_dict[k] = v
        
        return sorted([[k, v] for k, v in val_weight_dict.items()])
