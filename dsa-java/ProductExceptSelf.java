/*

Part 1: Java DSA (15 Mins) — Two-Pointer / Prefix Pattern

Problem: Product of Array Except Self (LeetCode #238)
• Prompt: Given an integer array nums of length n, return an array answer such that answer[i] is equal to the product of all elements of nums except nums[i].
• Constraints:
	• Must run in O(n) time.
	• Do not use the division operator (/).
	• Aim for O(1) extra space (excluding the output array answer).
• Example:
	• Input: nums = [1, 2, 3, 4] → Output: [24, 12, 8, 6]
	• Input: nums = [-1, 1, 0, -3, 3] → Output: [0, 0, 9, 0, 0]

*/
import java.util.*;

class ProductExceptSelf
{
	
	public static String productExceptSelf(int[] input)
	{
		int size = input.length;
		int result[] = new int[size];
		
		int leftProduct = 1;
		int index;
		for(index = 0 ; index < size ; index ++)
		{
			result[index] = leftProduct;
			leftProduct *= input[index];
		}
		
		int rightProduct = 1;
		for(index = size-1 ; index >= 0 ; index --)
		{
			result[index] *= rightProduct;
			rightProduct *= input[index];
		}
		String conversion = Arrays.toString(result);
		
		return conversion;
	}
	
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt(); // noe = no of elements
		int[] array = new int[noe];
		
		int index;
		for(index = 0; index < noe; index++)
		{
			array[index] = sc.nextInt();
		}
		
		System.out.println(productExceptSelf(array));
	
	}
}