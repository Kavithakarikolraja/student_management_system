/*
• Problem Statement: Given an integer array arr and a positive integer k, find the maximum sum of any contiguous subarray of size k.
• Input Format:
	• First line: n (size of array)
	• Second line: n space-separated integers
	• Third line: k (window size)
• Example:
	• arr =, k = 3 → 9 (from subarray ``: 5 + 1 + 3 = 9)
	• arr =, k = 2 → 7 (from subarray ``: 3 + 4 = 7)

*/
import java.util.*;

public class MaxSubSum
{
	public static int maximumSum(int[] arr,int k)
	{
		int sum = Integer.MIN_VALUE;
		int target = 0;
		
		for(int index=0; index<k; index++)
		{
			target += arr[index];
		}
		sum = Math.max(sum,target);
		for(int index = 0; index < arr.length-k ;index++)
		{
			target -= arr[index];
			target += arr[index+k];
			sum = Math.max(sum,target);
		}
		return sum;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] arr = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			arr[index] = sc.nextInt();
		}
		
		int k = sc.nextInt();
		
		System.out.print(maximumSum(arr,k));
	}
}