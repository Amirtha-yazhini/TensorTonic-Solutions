import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    sqSum=0
    sum=0
    n=len(x)
    for val in x:
        sqSum+=(val**2)
        sum+=val
    mean=sum/n
    var=(sqSum+(mean**2)*n-2*mean*sum)/(n-1)
    return {"variance": var, "standard_deviation":var**0.5}
    pass