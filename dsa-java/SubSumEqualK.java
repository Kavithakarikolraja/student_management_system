/*
• Prompt: Given an integer array nums (which can include negative numbers and zeros) 
and an integer k, return the total number of contiguous subarrays whose sum equals k.
• Example: nums =, k = 3 → Output: 2 ([1, 2] and [3]).
*/

import java.util.*;

class SubSumEqualK
{
	public static int countSubArray(int[] arr,int k)
	{
		Map<Integer,Integer> freq = new HashMap<>();
		
		int prefSum = 0;
		int count = 0;
		freq.put(0,1);
		for(int i=0;i<arr.length;i++)
		{
			prefSum += arr[i];
			
				if(freq.containsKey(prefSum-k))
				{
					count += freq.get(prefSum-k);
				}
			
			freq.put(prefSum,freq.getOrDefault(prefSum,0)+1);
		}
		return count;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		int[] arr = new int[n];
		
		for(int i=0;i<n;i++)
		{
			arr[i] = sc.nextInt();
		}
		
		int k = sc.nextInt();
		System.out.print(countSubArray(arr,k));
	}
}