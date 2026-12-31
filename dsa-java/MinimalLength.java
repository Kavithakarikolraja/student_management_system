/*
• Task: Given an array of positive integers nums and a positive integer target, return the minimal length of a contiguous subarray whose sum is greater than or equal to target. If there is no such subarray, return 0.
• Examples:
	• target = 7, nums = [2, 3, 1, 2, 4, 3] → Output: 2 (subarray [4, 3] has the minimal length)
	• target = 4, nums = [1, 4, 4] → Output: 1
	• target = 11, nums = [1, 1, 1, 1, 1, 1, 1, 1] → Output: 0
• Target Complexity: O(N) time, O(1)
*/import java.util.*;

class MinimalLength
{
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] arr = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			arr[index] = sc.nextInt();
		}
		int target = sc.nextInt();
		System.out.println(minimalLength(arr,target));
	}

	public static int minimalLength(int[] arr,int target)
	{
		int len = Integer.MAX_VALUE;
		int sum = 0;
		int left = 0;
		
		
		for (int right = 0; right < arr.length; right++) {
			
			sum += arr[right]; 

			while (sum >= target) { 
				len = Math.min(len, right - left + 1);
				sum -= arr[left];
				left++;
			}
		}

		return len==Integer.MAX_VALUE ? 0:len;
	}
	
}