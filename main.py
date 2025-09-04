# --- Function 1: Warm-up ---
def generate_greeting() -> str:
  """
  Generates a greeting string with a name.
  """
  # TODO: Change the name below to your name!
  name = "[Tyler Nissan]" 
  return f"Hello, Codespaces! My name is {name}."



# --- Function 2: For Loop, Range, If-Condition, and an Accumulator ---
def count_evens_in_range(start: int, end: int) -> int:
  """
  Counts the number of even integers within a given range.

  This function should use a for loop to iterate through numbers
  starting from 'start' up to (but not including) 'end'.
  Inside the loop, use a conditional (if statement) to check if a number
  is even. Use an accumulator variable to keep a running count.

  Example: count_evens_in_range(1, 8) should return 3, because the
  even numbers in that range are 2, 4, and 6.

  Args:
    start: The starting number of the range (inclusive).
    end: The ending number of the range (exclusive).
  
  Returns:
    The total count of even numbers found.
  """
  # TODO:

  # 1. Initialize an accumulator variable to 0.
  accumulator = 0

  # 2. Use a for loop with the range() function.
  for num in range(start, end):
  # 3. Inside the loop, check if the current number is even.
    if num % 2 == 0:
  # 4. If it is, increment your accumulator.
      accumulator += 1
  
  return accumulator 



# --- Function 3: For Loop, If-Else, and Multiple Accumulators ---
def tally_odd_and_even_sum(limit: int) -> str:
  """
  Calculates the sum of all odd numbers and the sum of all even numbers
  up to a given limit (exclusive).

  The function should return a formatted string summarizing the results.

  Example: tally_odd_and_even_sum(10) should process numbers 1 through 9.
  Evens (2,4,6,8) sum to 20. Odds (1,3,5,7,9) sum to 25.
  The function should return the string: "Evens sum: 20, Odds sum: 25"

  Args:
    limit: The upper bound for the calculation (exclusive).

  Returns:
    A formatted string with the sums of even and odd numbers.
  """
  # TODO: Implement your logic here.
  # 1. Initialize two accumulator variables: one for the even sum, one for the odd sum.
  even_sum = 0
  odd_sum = 0

  # 2. Loop from 1 up to (but not including) the limit.
  for num in range(1, limit):
  # 3. Use an if-else statement to check if the number is even or odd.
    if num % 2 == 0:
      even_sum += num
  else:
    odd_sum += num
  # 4. Add the number to the correct accumulator.

  return f"Evens sum: {even_sum}, Odds sum: {odd_sum}"  


# --- Main execution block for student testing ---
def main():
  print(generate_greeting())

  print("\n--- Testing Functions ---")

  # Test for count_evens_in_range
  start = 1
  end = 11 # will check numbers 1 through 10
  even_count = count_evens_in_range(start, end)

  print(f"Checking for evens between {start} and {end}...")
  print(f"Found {even_count} even numbers.") 
  # Expected: Found 5 even numbers.

  # Test for tally_odd_and_even_sum
  upper_limit = 10 # will check numbers 1 through 9
  result_string = tally_odd_and_even_sum(upper_limit)

  print(f"\nCalculating sums for numbers below {upper_limit}...")
  print(result_string) 
  # Expected: "Evens sum: 20, Odds sum: 25"


if __name__ == "__main__":
  main()
  # This allows the script to be run directly or imported without executing main()
  # If you run this script directly, it will execute the main() function.