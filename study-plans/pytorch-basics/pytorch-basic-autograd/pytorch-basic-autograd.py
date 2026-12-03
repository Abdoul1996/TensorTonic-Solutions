import torch

def compute_gradient(values: torch.Tensor) -> torch.Tensor:
    """
    Returns a float32 gradient tensor with the same shape as values.
    """
    x = values.to(dtype=torch.float32)

    # step 1: set up autograd 
    x.requires_grad=True

    # step 2: compute function 
    
    y = torch.sum((x**3 + 2 * x))

    # step 3: compute gradients 
    y.backward()

    return x.grad