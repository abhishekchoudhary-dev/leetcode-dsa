# Problem: Leetcode 672 - Bulb switcher II
# Difficulty: Medium
# Link: https://leetcode.com/problems/bulb-switcher-II/description/
# Time Complexity: O(n)
# Space Complexity: O(1) as we only store 4 states of button operations
# Approach: we basically map out all te possible button operations with 6 bits because if we model the possible configurations ba
# based on the 4 types of button presses provided, we realize taht only 6 unique configurations are possible and after that it starts to repeat
# So we take all possible options in the range and based on how many buttons are pressed if its below the total presses allowed
# then we check if th button combination will flip the button index odd number of times and if yes 
# that means that final state of that bulb with be in the ON state.


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        #pattern repeats after 6 operations
        button_operations = (
            0b111111,
            0b010101,
            0b101010,
            0b100100
        )
        n = min(n,6) # as it repeats so we only need 6 bulbs max
        unique_states = set()
        for button_combinations in range(16):
            buttons_pressed = button_combinations.bit_count()

            if buttons_pressed<=presses and buttons_pressed%2==presses%2:
                final_state = 0
                for button_index, operation in enumerate(button_operations):
                    if (button_combinations >> button_index) &1:
                        final_state^=operation
                final_state &= (1<<6) - 1
                final_state>>= (6-n)
                unique_states.add(final_state)
        return len(unique_states)