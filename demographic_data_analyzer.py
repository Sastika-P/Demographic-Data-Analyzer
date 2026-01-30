import pandas as pd
import unittest

def calculate_demographic_data(print_data=True):
    df = pd.read_csv('adult-data.csv')

    race_count = pd.Series(
        [(df.race == race).sum() for race in df['race'].unique()],
        index=df['race'].unique()
    )

    average_age_men = round(df.loc[df['sex'] == 'Male']['age'].mean(), 1)

    percentage_bachelors = round(
        len(df.loc[df['education'] == 'Bachelors']) / len(df) * 100, 1
    )

    higher_ed = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education = df.loc[higher_ed]
    lower_education = df.loc[~higher_ed]

    higher_education_rich = round(
        len(higher_education.loc[higher_education['salary'] == '>50K']) /
        len(higher_education) * 100, 1
    )

    lower_education_rich = round(
        len(lower_education.loc[lower_education['salary'] == '>50K']) /
        len(lower_education) * 100, 1
    )

    min_work_hours = df['hours-per-week'].min()

    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        len(num_min_workers.loc[num_min_workers['salary'] == '>50K']) /
        len(num_min_workers) * 100, 1
    )

    highest_earning_percentage_data = []
    for country in df['native-country'].unique():
        total_country_population = (df['native-country'] == country).sum()
        if total_country_population > 0:
            rich_in_country = ((df['native-country'] == country) &
                               (df['salary'] == '>50K')).sum()
            percentage = round(rich_in_country / total_country_population * 100, 1)
        else:
            percentage = 0.0
        highest_earning_percentage_data.append(percentage)

    highest_earning_percentage = pd.Series(
        highest_earning_percentage_data,
        index=df['native-country'].unique()
    )

    highest_earning_country = highest_earning_percentage.idxmax()
    highest_earning_country_percentage = highest_earning_percentage.max()

    top_IN_occupation = pd.Series(
        [
            ((df['native-country'] == 'India') &
             (df['salary'] == '>50K') &
             (df['occupation'] == occ)).sum()
            for occ in df['occupation'].unique()
        ],
        index=df['occupation'].unique()
    ).idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }


class DemographicAnalyzerTestCase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.data = calculate_demographic_data(print_data=False)

    def test_race_count(self):
        self.assertAlmostEqual(
            self.data['race_count'].tolist(),
            [27816, 3124, 1039, 311, 271]
        )

    def test_average_age_men(self):
        self.assertAlmostEqual(self.data['average_age_men'], 39.4)

    def test_percentage_bachelors(self):
        self.assertAlmostEqual(self.data['percentage_bachelors'], 16.4)

    def test_higher_education_rich(self):
        self.assertAlmostEqual(self.data['higher_education_rich'], 46.5)

    def test_lower_education_rich(self):
        self.assertAlmostEqual(self.data['lower_education_rich'], 17.4)

    def test_min_work_hours(self):
        self.assertEqual(self.data['min_work_hours'], 1)

    def test_rich_percentage(self):
        self.assertAlmostEqual(self.data['rich_percentage'], 10)

    def test_highest_earning_country(self):
        self.assertEqual(self.data['highest_earning_country'], 'Iran')

    def test_highest_earning_country_percentage(self):
        self.assertAlmostEqual(
            self.data['highest_earning_country_percentage'], 41.9
        )

    def test_top_IN_occupation(self):
        self.assertEqual(self.data['top_IN_occupation'], 'Prof-specialty')


if __name__ == "__main__":
    calculate_demographic_data()
    suite = unittest.TestSuite()
    suite.addTest(unittest.makeSuite(DemographicAnalyzerTestCase))
    runner = unittest.TextTestRunner()
    runner.run(suite)