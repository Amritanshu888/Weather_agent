## Custom function to get the weather informations and after that we will convert that function as a MCP tool and then we will be creating the servers
import urllib.request ## With this request i m going to send request to a particular url w.r.t the location and it will give u the real time weather informations and for this u don't need any kind of API Key

def get_weather(location: str) -> str:
    """
    Fetches the weather for a given location.

    Args:
       location (str): The city or location

    Returns:
        str: Concise weather information for the location 
    """
    ## Docstring helps the LLM to understand what this function is doing
    try:
        url = f"https://wttr.in/{location}?format=3"  ## Here in this url u enter any location and it will give u the weather for that location
        ## Now with the help of this url i will hit the request
        with urllib.request.urlopen(url) as response:
            ## Now from response itself i will be getting the informtion
            result = response.read().decode('utf-8').strip()
            # print(result)
            # return result
            return {
                "location": location,
                "weather": result,
                "status": "success"
            }
    except Exception as e:
        # return f"Error: {e}"
        return {
            "location": location,
            "status": "failed",
            "error": str(e)
        }
    
## Trying to hit this function:
# get_weather("New-York") # Example Usage    
## Run the file: python tools/weather.py
# Here u can enter different different locations and get the weather information.
# The above is the custom function we need to convert this function into MCP tool so that i can use it with my LLM.
# And my LLM will decide whether it has to use this tool or not.
